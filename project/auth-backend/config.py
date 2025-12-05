import os 
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL =os.getenv("MONGODB_URL")
JWT_SECRET=os.getenv("JWT_SECRET")