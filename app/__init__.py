#概括：初始化flask应用，配置数据库和用户登录管理器
#导入模块
from flask import Flask
from flask_sqlalchemy import SQLAlchemy  
from flask_login import LoginManager
import os
# 创建数据库和登录管理器的实例
db = SQLAlchemy()
login_manager = LoginManager()
# 定义工厂函数来创建Flask应用
def create_app():
    app = Flask(__name__)
    # 配置应用
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or 'sqlite:///../instance/tasks.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    # 导入并注册蓝图（在函数内部导入，避免循环导入）
    from app.auth import auth
    app.register_blueprint(auth)
    from app.routes import main
    app.register_blueprint(main)
    # 创建数据库表（在应用上下文中执行）
    with app.app_context():
        db.create_all()
    
    return app