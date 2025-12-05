from flask import Blueprint, request, jsonify 
from flask_bcrypt import Bcrypt 
from flask_jwt_extended import create_access_token 
from config import MONGODB_URL
from pymongo import MongoClient 

bcrypt = Bcrypt()
auth= Blueprint("auth",__name__)
client=MongoClient(MONGODB_URL)
db=client["auth_db"]
users=db["users"]

#register
@auth.route("/register", methods=["POST"])
def register():
    data=request.json 
    print("data from register route",data)
    name=data["name"]
    email=data["email"]
    password=data["password"]

    if users.find_one({"email":email}):
        return jsonify({"message":"Email already exists"}), 400
    
    hashed_pass=bcrypt.generate_password_hash(password).decode("utf-8")
    print("hashed password from register",hashed_pass)
    
    users.insert_one({
        "name":name, 
        "email":email,
        "password":hashed_pass
    })
    return jsonify({"message":"user registered successfully"}),201

@auth.route("/login", methods=["POST"])
def login():
    data= request.json
    email=data["email"]
    password=data["password"]
    
    #user existing or not
    user= users.find_one({"email":email})
    if not user:
        return jsonify({"message":"User does not exist"}),400
    
    if not bcrypt.check_password_hash(user["password"],password):
        return jsonify({"message":"Password is invalid"}),400
    
    token = create_access_token(identity=str(user["_id"]))
    return jsonify({"message":"Login Successful","token":token}),200