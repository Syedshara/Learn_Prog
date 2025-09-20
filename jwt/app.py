from flask import Flask, request, jsonify
from flask_cors import CORS
import jwt
import datetime

# --- Configuration ---
app = Flask(__name__)
# IMPORTANT: In a real app, this key should be complex and kept secret!
app.config['SECRET_KEY'] = 'your-super-secret-and-complex-key'
# Enable Cross-Origin Resource Sharing (CORS) to allow our frontend to talk to this backend
CORS(app)

# --- A Simple In-Memory User Database ---
# In a real app, you would query a real database.
users = {
    "mog": {
        "password": "password123",
        "profile_data": {
            "name": "Mog",
            "email": "mog@example.com",
            "city": "Chennai"
        }
    }
}

# --- API Endpoints ---

@app.route('/login', methods=['POST'])
def login():
    """Authenticates a user and returns a JWT."""
    auth = request.json
    if not auth or not auth.get('username') or not auth.get('password'):
        return jsonify({'message': 'Could not verify, missing fields'}), 400

    username = auth.get('username')
    password = auth.get('password')
    user = users.get(username)

    if user and user['password'] == password:
        # User is valid, now create the JWT payload
        token_payload = {
            'user_id': username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30) # Token expires in 30 minutes
        }
        # Encode the token
        token = jwt.encode(token_payload, app.config['SECRET_KEY'], algorithm='HS256')
        
        print(f"Token generated for user '{username}': {token}")
        return jsonify({'token': token})

    return jsonify({'message': 'Could not verify, invalid credentials'}), 401


@app.route('/profile', methods=['GET'])
def get_profile():
    """A protected endpoint that requires a valid JWT."""
    token = None
    # Check if the token is in the Authorization header
    if 'Authorization' in request.headers:
        # The header should be in the format "Bearer <token>"
        auth_header = request.headers['Authorization']
        try:
            token = auth_header.split(" ")[1]
        except IndexError:
            return jsonify({'message': 'Malformed token header'}), 400
    
    if not token:
        return jsonify({'message': 'Token is missing!'}), 401

    try:
        # 1. Decode the token using our secret key
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        
        # 2. Use the 'user_id' from the payload to fetch user data
        current_user_id = payload['user_id']
        profile_data = users.get(current_user_id, {}).get('profile_data')

        if not profile_data:
            return jsonify({'message': 'User not found!'}), 404

        return jsonify({'profile': profile_data})

    except jwt.ExpiredSignatureError:
        return jsonify({'message': 'Token has expired!'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'message': 'Token is invalid!'}), 401


if __name__ == '__main__':
    app.run(debug=True, port=5000)

