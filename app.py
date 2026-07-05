from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Saloni", "email": "saloni@example.com"},
    {"id": 2, "name": "Rahul", "email": "rahul@example.com"}
]

# GET all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# GET user by id
@app.route("/users/<int:id>", methods=["GET"])
def get_user(id):
    for user in users:
        if user["id"] == id:
            return jsonify(user)
    return jsonify({"message": "User not found"}), 404

# POST new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    users.append(data)
    return jsonify({
        "message": "User added successfully",
        "user": data
    }), 201

# PUT update user
@app.route("/users/<int:id>", methods=["PUT"])
def update_user(id):
    data = request.json

    for user in users:
        if user["id"] == id:
            user["name"] = data["name"]
            user["email"] = data["email"]
            return jsonify({
                "message": "User updated successfully",
                "user": user
            })

    return jsonify({"message": "User not found"}), 404

# DELETE user
@app.route("/users/<int:id>", methods=["DELETE"])
def delete_user(id):
    global users
    users = [user for user in users if user["id"] != id]
    return jsonify({"message": "User deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True)