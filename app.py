import os
import re
import string
import qrcode
import io
from datetime import datetime, timedelta
from functools import wraps
from urllib.parse import urlparse
from user_agents import parse

from flask import (
    Flask, render_template, request, redirect, url_for, 
    session, flash, jsonify, send_file, abort
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func, desc
from werkzeug.security import check_password_hash, generate_password_hash
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Flask App Configuration
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-change-in-production')

# Database configuration - use SQLite for local development if DATABASE_URL not provided
database_url = os.getenv('DATABASE_URL')
if not database_url:
    # Local development with SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shorturl.db'
else:
    # Production with PostgreSQL
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

# Database
db = SQLAlchemy(app)

# Admin credentials from environment variables
ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')

# ==================== DATABASE MODELS ====================

class Link(db.Model):
    """Model for shortened links"""
    __tablename__ = 'links'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False, index=True)
    target_url = db.Column(db.String(2000), nullable=False)
    is_active = db.Column(db.Boolean, default=True, index=True)
    click_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    clicks = db.relationship('Click', backref='link', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Link {self.code}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'code': self.code,
            'target_url': self.target_url,
            'is_active': self.is_active,
            'click_count': self.click_count,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class Click(db.Model):
    """Model for tracking clicks"""
    __tablename__ = 'clicks'
    
    id = db.Column(db.Integer, primary_key=True)
    link_id = db.Column(db.Integer, db.ForeignKey('links.id'), nullable=False, index=True)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(500))
    referrer = db.Column(db.String(500))
    device_type = db.Column(db.String(20))  # Mobile, Desktop, Tablet
    browser = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<Click {self.link_id} at {self.created_at}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'link_id': self.link_id,
            'ip_address': self.ip_address,
            'user_agent': self.user_agent,
            'referrer': self.referrer,
            'device_type': self.device_type,
            'browser': self.browser,
            'created_at': self.created_at.isoformat()
        }


# ==================== UTILITY FUNCTIONS ====================

def get_client_ip():
    """Get client IP address"""
    if request.headers.get('X-Forwarded-For'):
        return request.headers.get('X-Forwarded-For').split(',')[0]
    return request.remote_addr


def parse_user_agent(user_agent_string):
    """Parse user agent string to extract device and browser info"""
    try:
        ua = parse(user_agent_string)
        
        # Device type detection
        if ua.is_mobile:
            device_type = 'Mobile'
        elif ua.is_tablet:
            device_type = 'Tablet'
        else:
            device_type = 'Desktop'
        
        # Browser detection
        browser = ua.browser.family if ua.browser.family else 'Unknown'
        
        return device_type, browser
    except:
        return 'Unknown', 'Unknown'


def is_valid_url(url):
    """Validate URL format"""
    if not url:
        return False
    if not (url.startswith('http://') or url.startswith('https://')):
        return False
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False


def is_valid_code(code):
    """Validate code format (alphanumeric, hyphen, underscore)"""
    if not code:
        return False
    if len(code) < 1 or len(code) > 50:
        return False
    # Allow: lowercase, uppercase, digits, hyphen, underscore
    valid_chars = set(string.ascii_letters + string.digits + '-_')
    return all(c in valid_chars for c in code)


def generate_short_code(length=6):
    """Generate random short code"""
    chars = string.ascii_letters + string.digits + '-_'
    import random
    code = ''.join(random.choice(chars) for _ in range(length))
    
    # Ensure code is unique
    while Link.query.filter_by(code=code).first():
        code = ''.join(random.choice(chars) for _ in range(length))
    
    return code


def get_referrer_domain(referrer):
    """Extract domain from referrer URL"""
    if not referrer:
        return 'Direct'
    try:
        parsed = urlparse(referrer)
        return parsed.netloc or 'Direct'
    except:
        return 'Direct'


# ==================== AUTHENTICATION ====================

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Lütfen giriş yapınız.', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page - redirect to dashboard if logged in, else to login"""
    if 'admin_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            flash('Kullanıcı adı ve şifre gereklidir.', 'danger')
            return redirect(url_for('login'))
        
        # Simple authentication with environment variables
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session.permanent = True
            session['admin_id'] = 'admin'
            session['admin_username'] = username
            flash('Başarıyla giriş yaptınız.', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Kullanıcı adı veya şifre yanlış.', 'danger')
    
    return render_template('login.html')


@app.route('/logout')
def logout():
    """Admin logout"""
    session.clear()
    flash('Başarıyla çıkış yaptınız.', 'success')
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    """Admin dashboard"""
    total_links = Link.query.count()
    active_links = Link.query.filter_by(is_active=True).count()
    inactive_links = total_links - active_links
    
    total_clicks = db.session.query(func.sum(Link.click_count)).scalar() or 0
    
    # Top 5 most clicked links
    top_links = Link.query.order_by(desc(Link.click_count)).limit(5).all()
    
    # Last 10 created links
    recent_links = Link.query.order_by(desc(Link.created_at)).limit(10).all()
    
    # Last 10 clicks
    recent_clicks = Click.query.order_by(desc(Click.created_at)).limit(10).all()
    
    return render_template(
        'dashboard.html',
        total_links=total_links,
        active_links=active_links,
        inactive_links=inactive_links,
        total_clicks=total_clicks,
        top_links=top_links,
        recent_links=recent_links,
        recent_clicks=recent_clicks
    )


@app.route('/create', methods=['GET', 'POST'])
@login_required
def create_link():
    """Create new shortened link"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        target_url = request.form.get('target_url', '').strip()
        code = request.form.get('code', '').strip()
        
        # Validation
        if not title:
            flash('Başlık gereklidir.', 'danger')
            return render_template('create_link.html')
        
        if not target_url:
            flash('Uzun URL gereklidir.', 'danger')
            return render_template('create_link.html')
        
        if not is_valid_url(target_url):
            flash('Geçerli bir URL giriniz (http:// veya https:// ile başlamalı).', 'danger')
            return render_template('create_link.html')
        
        # Handle custom code
        if code:
            if not is_valid_code(code):
                flash('Kısa kod sadece harf, rakam, tire ve alt çizgi içerebilir.', 'danger')
                return render_template('create_link.html')
            
            # Check if code already exists
            if Link.query.filter_by(code=code).first():
                flash('Bu kısa kod zaten kullanılıyor.', 'danger')
                return render_template('create_link.html')
        else:
            # Generate random code
            code = generate_short_code()
        
        try:
            new_link = Link(
                title=title,
                code=code,
                target_url=target_url,
                is_active=True
            )
            db.session.add(new_link)
            db.session.commit()
            
            short_url = request.host_url.rstrip('/') + '/' + code
            flash(f'Link başarıyla oluşturuldu! Kısa URL: {short_url}', 'success')
            return redirect(url_for('list_links'))
        except Exception as e:
            db.session.rollback()
            flash(f'Bir hata oluştu: {str(e)}', 'danger')
            return render_template('create_link.html')
    
    return render_template('create_link.html')


@app.route('/links')
@login_required
def list_links():
    """List all links"""
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    pagination = Link.query.order_by(desc(Link.created_at)).paginate(
        page=page, per_page=per_page, error_out=False
    )
    links = pagination.items
    
    return render_template(
        'dashboard.html',
        links=links,
        pagination=pagination,
        show_links_table=True
    )


@app.route('/edit/<int:link_id>', methods=['GET', 'POST'])
@login_required
def edit_link(link_id):
    """Edit existing link"""
    link = Link.query.get_or_404(link_id)
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        target_url = request.form.get('target_url', '').strip()
        code = request.form.get('code', '').strip()
        is_active = request.form.get('is_active') == 'on'
        
        # Validation
        if not title:
            flash('Başlık gereklidir.', 'danger')
            return render_template('edit_link.html', link=link)
        
        if not target_url:
            flash('Uzun URL gereklidir.', 'danger')
            return render_template('edit_link.html', link=link)
        
        if not is_valid_url(target_url):
            flash('Geçerli bir URL giriniz (http:// veya https:// ile başlamalı).', 'danger')
            return render_template('edit_link.html', link=link)
        
        if code and code != link.code:
            if not is_valid_code(code):
                flash('Kısa kod sadece harf, rakam, tire ve alt çizgi içerebilir.', 'danger')
                return render_template('edit_link.html', link=link)
            
            # Check if new code already exists
            if Link.query.filter_by(code=code).first():
                flash('Bu kısa kod zaten kullanılıyor.', 'danger')
                return render_template('edit_link.html', link=link)
        
        try:
            link.title = title
            link.target_url = target_url
            link.code = code
            link.is_active = is_active
            link.updated_at = datetime.utcnow()
            
            db.session.commit()
            flash('Link başarıyla güncelleştirildi.', 'success')
            return redirect(url_for('dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f'Bir hata oluştu: {str(e)}', 'danger')
            return render_template('edit_link.html', link=link)
    
    return render_template('edit_link.html', link=link)


@app.route('/delete/<int:link_id>', methods=['POST'])
@login_required
def delete_link(link_id):
    """Delete link"""
    link = Link.query.get_or_404(link_id)
    
    try:
        db.session.delete(link)
        db.session.commit()
        flash('Link ve ilgili tıklama verileri başarıyla silindi.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Bir hata oluştu: {str(e)}', 'danger')
    
    return redirect(url_for('dashboard'))


@app.route('/toggle/<int:link_id>', methods=['POST'])
@login_required
def toggle_link_status(link_id):
    """Toggle link active/inactive status"""
    link = Link.query.get_or_404(link_id)
    
    try:
        link.is_active = not link.is_active
        db.session.commit()
        status = 'aktifleştirildi' if link.is_active else 'pasifleştirildi'
        flash(f'Link {status}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Bir hata oluştu: {str(e)}', 'danger')
    
    return redirect(url_for('dashboard'))


@app.route('/stats/<int:link_id>')
@login_required
def link_stats(link_id):
    """View detailed statistics for a link"""
    link = Link.query.get_or_404(link_id)
    
    clicks = Click.query.filter_by(link_id=link_id).order_by(desc(Click.created_at)).all()
    
    # Last 50 clicks
    recent_clicks = clicks[:50]
    
    # Clicks by day (last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    clicks_by_day = db.session.query(
        func.date(Click.created_at).label('date'),
        func.count(Click.id).label('count')
    ).filter(
        Click.link_id == link_id,
        Click.created_at >= thirty_days_ago
    ).group_by(
        func.date(Click.created_at)
    ).order_by('date').all()
    
    # Device type distribution
    device_stats = db.session.query(
        Click.device_type,
        func.count(Click.id).label('count')
    ).filter(Click.link_id == link_id).group_by(Click.device_type).all()
    
    # Top referrers
    referrer_stats = db.session.query(
        Click.referrer,
        func.count(Click.id).label('count')
    ).filter(Click.link_id == link_id).group_by(Click.referrer).order_by(desc('count')).limit(10).all()
    
    # Top IPs
    ip_stats = db.session.query(
        Click.ip_address,
        func.count(Click.id).label('count')
    ).filter(Click.link_id == link_id).group_by(Click.ip_address).order_by(desc('count')).limit(10).all()
    
    # Top browsers
    browser_stats = db.session.query(
        Click.browser,
        func.count(Click.id).label('count')
    ).filter(Click.link_id == link_id).group_by(Click.browser).order_by(desc('count')).limit(10).all()
    
    # Last click
    last_click = Click.query.filter_by(link_id=link_id).order_by(desc(Click.created_at)).first()
    
    return render_template(
        'stats.html',
        link=link,
        recent_clicks=recent_clicks,
        clicks_by_day=clicks_by_day,
        device_stats=device_stats,
        referrer_stats=referrer_stats,
        ip_stats=ip_stats,
        browser_stats=browser_stats,
        last_click=last_click,
        total_clicks=len(clicks)
    )


@app.route('/<code>')
def redirect_to_url(code):
    """Redirect to target URL"""
    link = Link.query.filter_by(code=code).first()
    
    if not link:
        return render_template('error.html', 
                             error_code=404,
                             error_message='Bu bağlantı bulunamadı.'), 404
    
    if not link.is_active:
        return render_template('error.html',
                             error_code=403,
                             error_message='Bu bağlantı artık aktif değil.'), 403
    
    try:
        # Record click
        device_type, browser = parse_user_agent(request.headers.get('User-Agent', ''))
        referrer = request.referrer or 'Direct'
        
        click = Click(
            link_id=link.id,
            ip_address=get_client_ip(),
            user_agent=request.headers.get('User-Agent', '')[:500],
            referrer=referrer[:500],
            device_type=device_type,
            browser=browser
        )
        
        link.click_count += 1
        db.session.add(click)
        db.session.commit()
    except Exception as e:
        # Log error but still redirect
        app.logger.error(f'Error recording click: {str(e)}')
        db.session.rollback()
    
    return redirect(link.target_url, code=302)


@app.route('/qr/<code>')
def generate_qr(code):
    """Generate QR code for a shortened URL"""
    link = Link.query.filter_by(code=code).first_or_404()
    
    # Generate full short URL
    short_url = request.host_url.rstrip('/') + '/' + code
    
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(short_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to bytes
        img_io = io.BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        
        return send_file(img_io, mimetype='image/png', as_attachment=True, 
                        download_name=f'qr_{code}.png')
    except Exception as e:
        abort(500)


@app.route('/api/copy-link/<int:link_id>')
@login_required
def api_copy_link(link_id):
    """API endpoint to get link info for copying"""
    link = Link.query.get_or_404(link_id)
    short_url = request.host_url.rstrip('/') + '/' + link.code
    
    return jsonify({
        'success': True,
        'short_url': short_url,
        'target_url': link.target_url
    })


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html',
                         error_code=404,
                         error_message='Sayfa bulunamadı.'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('error.html',
                         error_code=500,
                         error_message='Bir sunucu hatası oluştu. Lütfen daha sonra tekrar deneyiniz.'), 500


# ==================== DATABASE INITIALIZATION ====================

@app.before_request
def initialize_db():
    """Initialize database tables on first request"""
    db.create_all()


# ==================== MAIN ====================

if __name__ == '__main__':
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Run app
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_ENV') == 'development'
    )
