from flask import Flask, render_template, request, redirect, session, flash
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

#create app instance
app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

#DB Connection
def get_sql_db():
    db = sqlite3.connect("todo.db")
    db.row_factory = sqlite3.Row
    return db

