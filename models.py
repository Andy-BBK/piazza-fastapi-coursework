from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from database import Base
from sqlalchemy.sql import func
from datetime import datetime, timezone
from sqlalchemy.orm import relationship


post_topics = Table("post_topics", Base.metadata, Column( "post_id",
        Integer,
        ForeignKey("posts.id"),
        primary_key=True
    ),
    Column(
        "topic_id",
        Integer,
        ForeignKey("topics.id"),
        primary_key=True
    )
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)

    # Unique email
    email = Column(String, unique=True, index=True, nullable=False)

    # Storage for hashed password
    hashed_password = Column(String, nullable=False)
    reactions = relationship("Reaction", back_populates="user")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    reactions = relationship("Reaction", back_populates="post")
    topics = relationship("Topic", secondary=post_topics, back_populates="posts")
    comments = relationship("Comment",back_populates="post",cascade="all, delete-orphan")
  
class Reaction(Base):
    __tablename__ = "reactions"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )

    post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True
    )

    value = Column(String, nullable=False)

    user = relationship("User", back_populates="reactions")
    post = relationship("Post", back_populates="reactions")


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)

    posts = relationship(
        "Post",
        secondary=post_topics,
        back_populates="topics"
    )


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)

    post_id = Column(
        Integer,
        ForeignKey("posts.id"),
        nullable=False
    )

    author_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    body = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    post = relationship(
        "Post",
        back_populates="comments"
    )

    author = relationship("User")
