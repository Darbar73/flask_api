from flask import Flask, request, jsonify

app = Flask(__name__)

users = {
    1: {"name": "Rudrapratap", "email": "rudra@gmail.com"},
    2: {"name": "sneha", "email": "sneha123@gmail.com"}
}

current_id = 3 
@app.route('/users', methods=['GET'])
def get_all_users():
    return jsonify(users), 200 
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):

    if  user_id in users:
        return jsonify({user_id: users[user_id]}), 200

    return jsonify({"message": f"User with ID {user_id} not found"}), 404 

@app.route('/users', methods=['POST'])
def create_user():
 
    global current_id

    if not request.json or 'name' not in request.json or 'email' not in request.json:
        return jsonify({"message": "Invalid or missing JSON data (requires 'name' and 'email')"}), 400
    
    new_user_data = request.json
    
   
    user_id = current_id
    users[user_id] = new_user_data
    current_id += 1 
    return jsonify({"message": "User created successfully", "id": user_id, "user": new_user_data}), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    
    if user_id not in users:
        return jsonify({"message": f"User with ID {user_id} not found"}), 404
    
    if not request.json:
        return jsonify({"message": "Missing JSON data in request"}), 400
        
    update_data = request.json
    
    users[user_id].update(update_data)
    

    return jsonify({"message": "User updated successfully", "id": user_id, "user": users[user_id]}), 200

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:

        del users[user_id]

        return jsonify({"message": f"User with ID {user_id} deleted successfully"}), 200 
    
    return jsonify({"message": f"User with ID {user_id} not found"}), 404


if __name__ == '__main__':
    print("Flask App is running. Access it at http://127.0.0.1:5000/users")
    app.run(host='0.0.0.0', port=5000, debug=True)