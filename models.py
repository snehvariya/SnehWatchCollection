from flask_sqlalchemy import SQLAlchemy
from flask_caching import Cache

db = SQLAlchemy()
cache = Cache() # Naya Cache Memory Object

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    contact_id = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    company_name = db.Column(db.String(100), nullable=True)
    address = db.Column(db.String(300), nullable=True)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    brand = db.Column(db.String(50), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    main_image = db.Column(db.String(200), nullable=False)
    gallery_images = db.Column(db.Text, nullable=True)
    stock_badge = db.Column(db.String(50), nullable=True)