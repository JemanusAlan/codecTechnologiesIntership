from flask import Flask, request, jsonify
import bcrypt

from database import get_connection, create_table
from auth import create_token, verify_token

app = Flask(__name__)

create_table()


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    name = data["name"]
    email = data["email"]
    password = data["password"]

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (%s, %s, %s)
            """,
            (name, email, hashed_password.decode("utf-8"))
        )

        connection.commit()

        return jsonify({
            "message": "User registered successfully"
        }), 201

    except Exception:
        connection.rollback()

        return jsonify({
            "message": "Email already exists"
        }), 400

    finally:
        cursor.close()
        connection.close()


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data["email"]
    password = data["password"]

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, password FROM users WHERE email = %s",
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if not user:
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    user_id = user[0]
    hashed_password = user[1]

    password_valid = bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

    if not password_valid:
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    token = create_token(user_id)

    return jsonify({
        "message": "Login successful",
        "token": token
    }), 200


@app.route("/profile", methods=["GET"])
def profile():
    token = request.headers.get("Authorization")

    if not token:
        return jsonify({
            "message": "Token required"
        }), 401

    token = token.replace("Bearer ", "")

    payload = verify_token(token)

    if not payload:
        return jsonify({
            "message": "Invalid or expired token"
        }), 401

    return jsonify({
        "message": "Protected profile",
        "user_id": payload["user_id"]
    }), 200


if __name__ == "__main__":
    app.run(debug=True)