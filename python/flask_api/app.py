from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
#sample hard-coded data
students=[
    {"id":1,"name":"mounika","city":"vijayawada"},
    {"id":2,"name":"yashna", "city":"Ongole"},
    {"id":3,"name":"siva", "city":"Hyderabad"},
    {"id":4,"name":"ravi", "city":"Chennai"}
    
] 

@app.route("/",methods=["GET"])
def home():
    return jsonify({"message":"Welcome to demo session"})

@app.route("/retrieve", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/create-student", methods=["POST"])
def add_student():
    data =request.json
    print("data from react application",data)
    students.append(data)
    return jsonify({"message":"Student added successfully", "data":data}),201

if __name__ == "__main__":
    app.run(debug=True)