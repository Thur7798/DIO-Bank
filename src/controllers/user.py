from flask import Blueprint, request
from src.app import User, db
from http import HTTPStatus

app = Blueprint('user', __name__, url_prefix='/users')

def _create_user():
    data = request.json
    user = User(username=data['username'])
    db.session.add(user)
    db.session.commit()

def _get_users():
    users = User.query.all()
    return [{'id': user.id, 'username': user.username} for user in users]

@app.route('/', methods=['GET', 'POST'])
def handle_users():
    if request.method == 'GET':
        users = _get_users()
        return {'users': users}, HTTPStatus.OK
    elif request.method == 'POST':
        _create_user()
        return {'message': 'User created successfully'}, HTTPStatus.CREATED

@app.route('/<int:user_id>',methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if user:
        return {'id': user.id, 'username': user.username}, HTTPStatus.OK
    else:
        return {'message': 'User not found'}, HTTPStatus.NOT_FOUND

@app.route('/<int:user_id>',methods=['PATCH', 'PUT'])
def update_user(user_id):
    user = User.query.get(user_id)
    if user:
        data = request.json
        user.username = data['username']
        db.session.commit()
        return {'id': user.id, 'username': user.username}, HTTPStatus.OK
    else:
        return {'message': 'User not found'}, HTTPStatus.NOT_FOUND

@app.route('/<int:user_id>',methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return {'message': 'User deleted successfully'}, HTTPStatus.OK
    else:
        return {'message': 'User not found'}, HTTPStatus.NOT_FOUND