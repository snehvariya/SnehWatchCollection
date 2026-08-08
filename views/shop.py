from flask import Blueprint, render_template, request
from models import Product

shop_bp = Blueprint('shop', __name__)

@shop_bp.route('/')
def index(): # 'home' ko 'index' kar diya gaya hai
    category_filter = request.args.get('category')
    search_query = request.args.get('search')
    max_price = request.args.get('max_price', type=int)
    sort_by = request.args.get('sort') # Dropdown se sort value lene ke liye

    products = Product.query

    # 1. Filters apply karna
    if category_filter:
        products = products.filter_by(category=category_filter)
    if search_query:
        products = products.filter(Product.brand.ilike(f'%{search_query}%'))
    if max_price:
        products = products.filter(Product.price <= max_price)

    # 2. Sorting aur Default Order Logicfrom flask import Blueprint, render_template, request
from models import Product

shop_bp = Blueprint('shop', __name__)

@shop_bp.route('/')
def index(): 
    category_filter = request.args.get('category')
    search_query = request.args.get('search')
    max_price = request.args.get('max_price', type=int)
    sort_by = request.args.get('sort') 

    products = Product.query

    if category_filter:
        products = products.filter_by(category=category_filter)
    if search_query:
        products = products.filter(Product.brand.ilike(f'%{search_query}%'))
    if max_price:
        products = products.filter(Product.price <= max_price)

    if sort_by == 'low_to_high':
        products = products.order_by(Product.price.asc())
    elif sort_by == 'high_to_low':
        products = products.order_by(Product.price.desc())
    else:
        products = products.order_by(Product.id.desc())

    trending_products = products.all()
    return render_template('index.html', products=trending_products, max_price=max_price or 5000, current_sort=sort_by)

@shop_bp.route('/product/<int:id>')
def product_detail(id):
    product = Product.query.get_or_404(id)
    wa_number = "918320124739"
    
    domain = "https://nehvariya14.pythonanywhere.com"
    img_url = f"{domain}/static/uploads/{product.main_image}"
    
    item_type = "sunglass" if product.category == 'Sunglasses' else "watch"
    wa_msg = f"Hi Sneh, I want this {item_type} ({product.brand} {product.name}). Price: Rs {product.price}. Photo: {img_url}"
    
    return render_template('product_detail.html', product=product, wa_number=wa_number, wa_msg=wa_msg)
