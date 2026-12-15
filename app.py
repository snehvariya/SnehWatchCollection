from flask import Flask
from models import db
from views.auth import auth_bp
from views.shop import shop_bp
from views.admin import admin_bp
import os

app = Flask(__name__)

# Config Settings
app.secret_key = '2f8a9b3c7d6e1f0a2b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///watch_collection.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Image Upload Settings
UPLOAD_FOLDER = os.path.join(app.root_path, 'static/uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Init Database
db.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(shop_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')

# Create Database Tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
from flask import Flask
from models import db
from views.auth import auth_bp
from views.shop import shop_bp
from views.admin import admin_bp
import os

app = Flask(__name__)

# Config Settings
app.secret_key = '2f8a9b3c7d6e1f0a2b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///watch_collection.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Image Upload Settings
UPLOAD_FOLDER = os.path.join(app.root_path, 'static/uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Init Database
db.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(shop_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')

# Create Database Tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

