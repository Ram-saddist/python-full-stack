from flask import Flask 
from flask_jwt_extended import JWTManager 
from auth.routes import auth 
from config import JWT_SECRET

app = Flask(__name__)

app.config["JWT_SECRET_KEY"]= JWT_SECRET
jwt = JWTManager(app)

app.register_blueprint(auth,url_prefix="/api/auth")

@app.route("/")
def home():
    return "Flask authentication API Running"

if __name__== "__main__":
    app.run(debug=True)