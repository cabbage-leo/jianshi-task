# 用户登陆认证
# 蓝图定义和导入
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from app.models import User
from app import db

auth = Blueprint('auth', __name__)
# 注册路由
@auth.route('/register', methods=['GET', 'POST'])
def register():
    # 如果用户已登录，重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        # 验证输入数据
        if not username or not email or not password:
            flash('请填写所有必填字段', 'error')
            return render_template('auth/register.html')
        
        # 检查用户名是否已存在
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('用户名已存在，请选择其他用户名', 'error')
            return render_template('auth/register.html')
        
        # 检查邮箱是否已存在
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            flash('邮箱已被注册，请使用其他邮箱', 'error')
            return render_template('auth/register.html')
        
        # 创建新用户（密码哈希）
        new_user = User(
            username=username,
            email=email,
            password=generate_password_hash(password, method='pbkdf2:sha256')
        )
        
        try:
            # 保存到数据库
            db.session.add(new_user)
            db.session.commit()
            
            # 自动登录新用户
            login_user(new_user)
            flash('注册成功！欢迎使用简事', 'success')
            return redirect(url_for('main.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash('注册失败，请稍后重试', 'error')
            return render_template('auth/register.html')
    
    # GET 请求：显示注册表单
    return render_template('auth/register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    # 如果用户已登录，重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = bool(request.form.get('remember'))
        
        # 验证输入数据
        if not username or not password:
            flash('请输入用户名和密码', 'error')
            return render_template('auth/login.html')
        
        # 查询用户
        user = User.query.filter_by(username=username).first()
        
        # 验证用户存在且密码正确
        if user and check_password_hash(user.password, password):
            login_user(user, remember=remember)
            flash('登录成功！', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('用户名或密码错误', 'error')
            return render_template('auth/login.html')
    
    # GET 请求：显示登录表单
    return render_template('auth/login.html')

@auth.route('/logout')
def logout():
    logout_user()
    flash('您已成功登出', 'info')
    return redirect(url_for('main.dashboard'))