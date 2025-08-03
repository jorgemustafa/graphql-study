import strawberry
from typing import List, Optional
from models import User, Post, users_db, posts_db

@strawberry.type
class UserType:
    id: int
    name: str
    email: str
    age: Optional[int] = None
    
    @strawberry.field
    def posts(self) -> List["PostType"]:
        return [PostType.from_model(post) for post in posts_db if post.author_id == self.id]

@strawberry.type
class PostType:
    id: int
    title: str
    content: str
    author_id: int
    
    @strawberry.field
    def author(self) -> Optional[UserType]:
        user = next((u for u in users_db if u.id == self.author_id), None)
        return UserType.from_model(user) if user else None
    
    @classmethod
    def from_model(cls, post: Post):
        return cls(
            id=post.id,
            title=post.title,
            content=post.content,
            author_id=post.author_id
        )

# Extend UserType with from_model method
UserType.from_model = classmethod(lambda cls, user: cls(
    id=user.id,
    name=user.name,
    email=user.email,
    age=user.age
))

@strawberry.input
class CreateUserInput:
    name: str
    email: str
    age: Optional[int] = None

@strawberry.input
class CreatePostInput:
    title: str
    content: str
    author_id: int

@strawberry.type
class Query:
    @strawberry.field
    def users(self) -> List[UserType]:
        return [UserType.from_model(user) for user in users_db]
    
    @strawberry.field
    def user(self, id: int) -> Optional[UserType]:
        user = next((u for u in users_db if u.id == id), None)
        return UserType.from_model(user) if user else None
    
    @strawberry.field
    def posts(self) -> List[PostType]:
        return [PostType.from_model(post) for post in posts_db]
    
    @strawberry.field
    def post(self, id: int) -> Optional[PostType]:
        post = next((p for p in posts_db if p.id == id), None)
        return PostType.from_model(post) if post else None

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_user(self, input: CreateUserInput) -> UserType:
        new_id = max([u.id for u in users_db], default=0) + 1
        new_user = User(id=new_id, name=input.name, email=input.email, age=input.age)
        users_db.append(new_user)
        return UserType.from_model(new_user)
    
    @strawberry.mutation
    def create_post(self, input: CreatePostInput) -> PostType:
        new_id = max([p.id for p in posts_db], default=0) + 1
        new_post = Post(id=new_id, title=input.title, content=input.content, author_id=input.author_id)
        posts_db.append(new_post)
        return PostType.from_model(new_post)

schema = strawberry.Schema(query=Query, mutation=Mutation)