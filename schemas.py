from pydantic import BaseModel, ConfigDict, EmailStr, Field, AwareDatetime, field_validator
from datetime import datetime, timezone

# Request body for registration.
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=6)


# Request body for login.
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Response body for a user.
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


# Response body returned after login.
class TokenResponse(BaseModel):
    access_token: str
    token_type: str


# Data accepted when creating a post.
# This schema describes the request body for POST /courses.
class PostCreate(BaseModel):
    # Field adds validation rules before the route function runs.
    title: str = Field(min_length=1)
    body: str = Field(min_length=1)
    expires_at: AwareDatetime

    @field_validator("expires_at")
    @classmethod
    def check_future_expiry(cls, value):
        if value <= datetime.now(timezone.utc):
            raise ValueError("Expiry must be in the future")

        return value.astimezone(timezone.utc)

# Data returned by the API.
# This schema describes the response shape sent back to the client.
class PostResponse(BaseModel):
    id: int
    author_id: int
    title: str
    body: str
    created_at: datetime
    expires_at: datetime

    # This allows Pydantic to read values from SQLAlchemy objects.
    model_config = ConfigDict(from_attributes=True)

    @field_validator("created_at", "expires_at")
    @classmethod
    def ensure_utc(cls, value):
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)

        return value.astimezone(timezone.utc)