from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:sujith2004@localhost:3306/testdb"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128))

class Emp(db.Model):
    eid = db.Column(db.Integer, primary_key=True)
    ename = db.Column(db.String(128))

class Manager(db.Model):
    mid = db.Column(db.Integer, primary_key=True)
    mname = db.Column(db.String(128))

if __name__ == "__main__":
    app.run(debug=True)
