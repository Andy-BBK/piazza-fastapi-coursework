from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Literal
from datetime import datetime, timezone

import models
import schemas
from database import get_db
from security import get_current_user

router = APIRouter()

@router.post(
    "/posts", response_model=schemas.PostResponse,status_code=201)
def create_post(post_data: schemas.PostCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # post_data has already been checked by Pydantic.

    post = models.Post(
        author_id=current_user.id,
        title=post_data.title,
        body=post_data.body,
        expires_at=post_data.expires_at
    )

    try:
        
        db.add(post)
        
        # Find or create the topics selected by the user.
        for topic_name in dict.fromkeys(post_data.topics):
            topic = db.query(models.Topic).filter(
                models.Topic.name == topic_name
            ).first()

            if topic is None:
                topic = models.Topic(name=topic_name)
                db.add(topic)

            # Associate this topic with the new post.
            post.topics.append(topic)

        db.commit()
        db.refresh(post)
        return post

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Post code already exists")

@router.get(
    "/posts",
    response_model=list[schemas.PostWithReactions]
)
def get_posts(
    topic: Literal["Politics", "Health", "Sport", "Tech"] | None = None,
    status: Literal["Live", "Expired"] | None = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    query = (
        db.query(
            models.Post,

            func.count(models.Reaction.post_id).filter(
                models.Reaction.value == "like"
            ).label("like_count"),

            func.count(models.Reaction.post_id).filter(
                models.Reaction.value == "dislike"
            ).label("dislike_count")
        )
        .outerjoin(
            models.Reaction,
            models.Reaction.post_id == models.Post.id
        )
    )

    # Apply the topic filter only when one is provided.
    if topic is not None:
        query = query.join(models.Post.topics).filter(
            models.Topic.name == topic
        )

    # Execute the query after applying the filter
    results = query.group_by(models.Post.id).all()
    posts = []

    for post, likes, dislikes in results:

        # Find out whether this post is Live or Expired
        post_status = schemas.get_post_status(post.expires_at)

        # Skip posts that do not match the status filter
        if status is not None and post_status != status:
            continue
        post_dict = dict(post.__dict__)
        post_dict.pop("_sa_instance_state", None)

        post_dict["topics"] = [
        topic.name for topic in post.topics
    ]

        post_dict["comments"] = post.comments

        post_dict["like_count"] = likes
        post_dict["dislike_count"] = dislikes

        posts.append(post_dict)

    return posts


@router.get("/posts/{posts_id}", response_model=schemas.PostResponse)
def get_course(posts_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)
):
   
    posts = db.query(models.Post).filter(models.Post.id == posts_id).first()

    if posts is None:
        raise HTTPException(status_code=404, detail="Post not found")

    return posts   

@router.put("/posts/{post_id}/reaction")
def set_reaction(
    post_id: int,
    reaction: schemas.ReactionCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    # Check that the post exists
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check if post is expired
    if schemas.get_post_status(post.expires_at) == "Expired":
        raise HTTPException(
            status_code=409,
            detail="Cannot react to an expired post"
        )

    # The author cannot react to their own post
    if post.author_id == current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You cannot react to your own post"
        )

    # Find this user's existing reaction
    existing_reaction = db.query(models.Reaction).filter(
        models.Reaction.user_id == current_user.id,
        models.Reaction.post_id == post_id
    ).first()

    if existing_reaction:
        # Change the existing like or dislike
        existing_reaction.value = reaction.value
    else:
        # Create a reaction if one does not already exist
        new_reaction = models.Reaction(
            user_id=current_user.id,
            post_id=post_id,
            value=reaction.value
        )

        db.add(new_reaction)

    db.commit()

    # Count likes and dislikes separately
    likes = db.query(models.Reaction).filter(
        models.Reaction.post_id == post_id,
        models.Reaction.value == "like"
    ).count()

    dislikes = db.query(models.Reaction).filter(
        models.Reaction.post_id == post_id,
        models.Reaction.value == "dislike"
    ).count()

    return {
        "post_id": post_id,
        "like_count": likes,
        "dislike_count": dislikes
    }

@router.post(
    "/posts/{post_id}/comments",
    response_model=schemas.CommentResponse,
    status_code=201
)
def add_comment(
    post_id: int,
    comment_data: schemas.CommentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # SQLite may return a datetime without timezone information.
    expires_at = post.expires_at

    if expires_at.tzinfo is None or expires_at.utcoffset() is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    else:
        expires_at = expires_at.astimezone(timezone.utc)

    # Expired posts remain readable but cannot receive comments.
    if datetime.now(timezone.utc) >= expires_at:
        raise HTTPException(
            status_code=409,
            detail="Cannot comment on an expired post"
        )

    new_comment = models.Comment(
        post_id=post_id,
        author_id=current_user.id,
        body=comment_data.body
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment
