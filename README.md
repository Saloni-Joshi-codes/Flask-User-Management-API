# Flask User Management API

## Description
A simple REST API built using Python Flask to perform CRUD operations on user data.

## Features
- Get all users
- Add a new user
- Update an existing user
- Delete a user

## Technologies Used
- Python
- Flask
- Thunder Client

## API Endpoints

### GET
GET /users
Returns all users.

### POST
POST /users
Adds a new user.

Example:
{
  "id": 3,
  "name": "Priya",
  "email": "priya@example.com"
}

### PUT
PUT /users/<id>
Updates a user by ID.

### DELETE
DELETE /users/<id>
Deletes a user by ID.

## Run the Project

Install Flask

```
pip install flask
```

Run the application

```
python app.py
```

Server URL

```
http://127.0.0.1:5000
```

## Author

Saloni Joshi