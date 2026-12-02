from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
import os
from dotenv import load_dotenv

load_dotenv() #automatically load environment variables from .env file

db_config ={
    'db_host': "database-1.c52skac6mklu.eu-north-1.rds.amazonaws.com",
    "db_name": "postgres",
    "db_user": "postgres",
    "db_pass": "binarycode",
    "db_port": "5432"
}




app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///travelodge.db')  # Use the DATABASE_URL from .env or default to SQLite

app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql://{db_config['db_user']}:{db_config['db_pass']}@{db_config['db_host']}:{db_config['db_port']}/{db_config['db_name']}"
app.config['SECRET_KEY'] = '@binary12345'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# view 
from app import view
from app import database

# initialize database
with app.app_context():
    db.create_all()





