from typing import List, Optional
from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    email: str
    age: Optional[int] = None

@dataclass
class Post:
    id: int
    title: str
    content: str
    author_id: int

# Mock database
users_db: List[User] = [
    User(id=1, name="Alice Johnson", email="alice@example.com", age=28),
    User(id=2, name="Bob Smith", email="bob@example.com", age=32),
    User(id=3, name="Charlie Brown", email="charlie@example.com", age=25),
]

posts_db: List[Post] = [
    Post(id=1, title="GraphQL Basics", content="Learning GraphQL fundamentals", author_id=1),
    Post(id=2, title="FastAPI Tutorial", content="Building APIs with FastAPI", author_id=2),
    Post(id=3, title="Python Tips", content="Advanced Python techniques", author_id=1),
]