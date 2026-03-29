from flask import Blueprint, request, jsonify
from app.models.user import User
from app import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"], password=data["password"]).first()
    if not user:
        return jsonify({"code": 401, "msg": "账号或密码错误"})
    return jsonify({
        "code": 200,
        "data": {"id": user.id, "username": user.username, "role": user.role}
    })

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    user = User(username=data["username"], password=data["password"], role=data["role"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"code": 200, "msg": "注册成功"})from flask import Blueprint, request, jsonify
from app.models.user import User
from app import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"], password=data["password"]).first()
    if not user:
        return jsonify({"code": 401, "msg": "账号或密码错误"})
    return jsonify({
        "code": 200,
        "data": {"id": user.id, "username": user.username, "role": user.role}
    })

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    user = User(username=data["username"], password=data["password"], role=data["role"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"code": 200, "msg": "注册成功"})