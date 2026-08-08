from flask import Blueprint, request, render_template, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        contact_id = request.form.get('contact_id')
        password = request.form.get('password')
        company_name = request.form.get('company_name')
        address = request.form.get('address')
        
        if User.query.filter_by(contact_id=contact_id).first():
            flash("Yeh ID pehle se registered hai! Kripya Login karein.")
            return redirect(url_for('auth.login'))
            
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(contact_id=contact_id, password=hashed_password, company_name=company_name, address=address)
        db.session.add(new_user)
        db.session.commit()
        
        flash("Registration successful! Ab aap login kar sakte hain.")
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        contact_id = request.form.get('contact_id')
        password = request.form.get('password')
        
        # Admin Login
        if contact_id == '8320124739' and password == '8320@266':
            session['admin_logged_in'] = True
            return redirect(url_for('admin.dashboard'))
            
        # User Login
        user = User.query.filter_by(contact_id=contact_id).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['contact_id'] = user.contact_id
            # CHANGE: shop.home ko shop.index kar diya gaya hai
            return redirect(url_for('shop.index'))
            
        flash("Invalid Mobile/Email or Password!")
        return redirect(url_for('auth.login'))
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    # CHANGE: shop.home ko shop.index kar diya gaya hai
    return redirect(url_for('shop.index'))
