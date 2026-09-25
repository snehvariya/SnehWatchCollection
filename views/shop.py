from flask import Blueprint, render_template, request
from models import Product
from sqlalchemy import or_
from sqlalchemy.sql import func

shop_bp = Blueprint('shop', __name__)

@shop_bp.route('/')
def index(): 
    category_filter = request.args.get('category')
    search_query = request.args.get('search')
    describe_query = request.args.get('describe')
    max_price = request.args.get('max_price', type=int)
    sort_by = request.args.get('sort') 
    
    products = Product.query
    
    # 1. Category Filter
    if category_filter:
        products = products.filter_by(category=category_filter)
        
    # 2. Basic Brand Search
    if search_query:
        products = products.filter(Product.brand.ilike(f'%{search_query}%'))
        
    # 3. SMART SEARCH (Describe feature)
    if describe_query:
        search_term = f'%{describe_query}%'
        products = products.filter(or_(
            Product.name.ilike(search_term),
            Product.brand.ilike(search_term),
            Product.category.ilike(search_term)
        ))
        
    # 4. Budget Filter
    if max_price:
        products = products.filter(Product.price <= max_price)
        
    # 5. Sorting Logic
    if sort_by == 'low_to_high':
        products = products.order_by(Product.price.asc())
    elif sort_by == 'high_to_low':
        products = products.order_by(Product.price.desc())
    else:
        products = products.order_by(Product.id.desc())
        
    trending_products = products.all()
    
    # NEW: Fetch 5 random products for the Cinematic Showcase
    featured_reels = Product.query.order_by(func.random()).limit(5).all()
    return render_template('index.html', products=trending_products, max_price=max_price or 5000, current_sort=sort_by, featured_reels=featured_reels)

@shop_bp.route('/product/<int:id>')
def product_detail(id):
    product = Product.query.get_or_404(id)
    wa_number = "918320124739"
    
    domain = "[https://nehvariya14.pythonanywhere.com](https://nehvariya14.pythonanywhere.com)"
    img_url = f"{domain}/static/uploads/{product.main_image}"
    
    item_type = "sunglass" if product.category == 'Sunglasses' else "watch"
    
    # Clean WhatsApp message format to ensure the image link opens directly without errors
    wa_msg = f"Hi Sneh, I want this {item_type} *{product.brand} {product.name}*. Price: *Rs {product.price}*. Photo link: {img_url}"
    
    # NEW: Fetch Related Products (Same category, excluding current product)
    related_products = Product.query.filter(
        Product.category == product.category,
        Product.id != product.id
    ).order_by(func.random()).limit(5).all()
    
    return render_template('product_detail.html', product=product, wa_number=wa_number, wa_msg=wa_msg, related_products=related_products)

# NEW: About Us Route
@shop_bp.route('/about')
def about():
    return render_template('about.html')
"[cite: 5]"