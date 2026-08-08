from flask import Flask
from models import db, cache
from views.auth import auth_bp
from views.shop import shop_bp
from views.admin import admin_bp
import os

app = Flask(__name__)

# Config Settings
app.secret_key = '2f8a9b3c7d6e1f0a2b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e'

# --- POSTGRESQL CLOUD DATABASE CONFIGURATION ---
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    'DATABASE_URL', 
    'postgresql://neondb_owner:npg_ptQ7x6DaTnzM@ep-sweet-king-azo58qyn-pooler.c-3.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# --- REDIS CACHE CONFIGURATION ---
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_URL'] = 'rediss://default:gQAAAAAAAeb5AAIgcDJmNTNmMmI5MjZkMDA0NDNkYmM3YmY3YzdjMjIyMTU1OQ@simple-wallaby-124665.upstash.io:6379'
app.config['CACHE_DEFAULT_TIMEOUT'] = 60 # Data 60 seconds tak RAM mein rahega

# Image Upload Settings
UPLOAD_FOLDER = os.path.join(app.root_path, 'static/uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Init Database & Cache
db.init_app(app)
cache.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(shop_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')

# Create Database Tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)