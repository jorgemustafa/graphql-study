# GraphQL Study Project

This is an educational project designed to study and demonstrate GraphQL concepts using Python. It builds a simple GraphQL API with FastAPI and Strawberry, featuring basic CRUD operations for users and posts, along with relationship resolutions, using a mock in-memory database. The primary purpose is to learn GraphQL schema design, queries, mutations, and integrations.

## Key Learning Objectives
- Understanding GraphQL schemas, types, and resolvers
- Implementing queries and mutations
- Handling relationships between entities (e.g., users and posts)
- Integrating GraphQL with FastAPI for a web API
- Using GraphiQL for interactive testing

## Features
- Query all users or a specific user with associated posts
- Query all posts or a specific post with author details
- Create new users and posts via mutations

## Requirements
- Python >= 3.10
- Dependencies: FastAPI, Strawberry (GraphQL), Uvicorn (ASGI server)

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd graphql-sample
   ```

2. Install dependencies (using uv):
   ```
   uv sync
   ```
   (This will create a virtual environment and install dependencies from pyproject.toml.)

## Running the Application
Start the server:
```
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Access the API at `http://localhost:8000`. Use `http://localhost:8000/graphql` for the GraphiQL playground to test queries and mutations.

## Example GraphQL Operations

### Query Users with Posts
```graphql
query {
  users {
    id
    name
    email
    age
    posts {
      id
      title
    }
  }
}
```

### Create a User (Mutation)
```graphql
mutation {
  createUser(input: {name: "Study User", email: "study@graphql.com", age: 28}) {
    id
    name
    email
    age
  }
}
```

### Query a Post with Author
```graphql
query {
  post(id: 1) {
    id
    title
    content
    author {
      name
      email
    }
  }
}
```

## Project Structure
- `main.py`: Entry point for FastAPI app and GraphQL setup.
- `schema.py`: Defines GraphQL types, queries, mutations, and resolvers.
- `models.py`: Data models and in-memory mock database.
- `pyproject.toml`: Dependency management with Poetry.

This project serves as a hands-on way to study GraphQL fundamentals. Experiment with the schema and add more features to deepen your understanding!
- `pyproject.toml`: Dependency management with uv.