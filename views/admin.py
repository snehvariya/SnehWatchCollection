from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
from models import db, Product
import os
from PIL import Image  # Ensure Pillow is installed: pip install Pillow

admin_bp = Blueprint('admin', __name__)

# --- SMART COMPRESSION FUNCTION ---
def process_and_save_file(file_obj, upload_folder, filename):
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    filepath = os.path.join(upload_folder, filename)
    
    # Video files ko bina change kiye save karo
    if ext in ['mp4', 'mov', 'webm']:
        file_obj.save(filepath)
    else:
        # Images ke liye compression logic
        try:
            img = Image.open(file_obj)
            # JPG conversion
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            
            # Resize: Image ko 700x700px tak scale down karo
            img.thumbnail((700, 700))
            
            # Save: Quality 50 aur optimize=True se size 50-60KB ke beech aayega
            img.save(filepath, "JPEG", optimize=True, quality=50)
        except Exception:
            # Agar koi error aaye toh normal save karo
            file_obj.save(filepath)
# ----------------------------------

@admin_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('auth.login'))
from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
from models import db, Product
import os
from PIL import Image  # Ensure Pillow is installed: pip install Pillow

admin_bp = Blueprint('admin', __name__)

# --- SMART COMPRESSION FUNCTION ---
def process_and_save_file(file_obj, upload_folder, filename):
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    filepath = os.path.join(upload_folder, filename)
    
    # Video files ko bina change kiye save karo
    if ext in ['mp4', 'mov', 'webm']:
        file_obj.save(filepath)
    else:
        # Images ke liye compression logic
        try:
            img = Image.open(file_obj)
            # JPG conversion
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            
            # Resize: Image ko 700x700px tak scale down karo
            img.thumbnail((700, 700))
            
            # Save: Quality 50 aur optimize=True se size 50-60KB ke beech aayega
            img.save(filepath, "JPEG", optimize=True, quality=50)
        except Exception:
            # Agar koi error aaye toh normal save karo
            file_obj.save(filepath)
# ----------------------------------

@admin_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        name = request.form.get('name')
        brand = request.form.get('brand')
        category = request.form.get('category')
        price = request.form.get('price')

        main_image = request.files.get('main_image')
        gallery_files = request.files.getlist('gallery_images')

        main_filename = None
        gallery_filenames = [] 

        # Main image processing
        if main_image and main_image.filename != '':
            main_filename = secure_filename(main_image.filename)
            process_and_save_file(main_image, current_app.config['UPLOAD_FOLDER'], main_filename)

        # Gallery images processing
        for file in gallery_files:
            if file and file.filename != '':
                filename = secure_filename(file.filename)
                process_and_save_file(file, current_app.config['UPLOAD_FOLDER'], filename)
                gallery_filenames.append(filename) 

        gallery_string = ",".join(gallery_filenames) if gallery_filenames else None

        new_prod = Product(
            name=name, brand=brand, category=category, price=price,
            main_image=main_filename, gallery_images=gallery_string
        )
        db.session.add(new_prod)
        db.session.commit()
        return redirect(url_for('admin.dashboard'))
        
    products = Product.query.all()
    return render_template('admin_dashboard.html', products=products)

@admin_bp.route('/delete/<int:id>')
def delete_product(id):
    if not session.get('admin_logged_in'): 
        return redirect(url_for('auth.login'))
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('auth.login'))

    product = Product.query.get_or_404(id)

    if request.method == 'POST':
        product.name = request.form.get('name')
        product.brand = request.form.get('brand')
        product.category = request.form.get('category')
        product.price = request.form.get('price')

        main_image = request.files.get('main_image')
        if main_image and main_image.filename != '':
            main_filename = secure_filename(main_image.filename)
            process_and_save_file(main_image, current_app.config['UPLOAD_FOLDER'], main_filename)
            product.main_image = main_filename

        db.session.commit()
        return redirect(url_for('admin.dashboard'))

    return render_template('edit_product.html', product=product)
