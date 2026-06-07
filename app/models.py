#概括：定义user和task数据模型
# 导入模块
from flask_login import UserMixin
from datetime import datetime
from app  import db, login_manager
# User模型类（用户登陆数据）
class User(UserMixin , db.Model):
    __tablename__ = 'users'  # 显式指定表名为users
    id = db.Column(db.Integer, primary_key=True)  # 用户ID
    username = db.Column(db.String(20), unique=True, nullable=False)  # 用户名
    email = db.Column(db.String(120), unique=True, nullable=False)  # 邮箱
    password = db.Column(db.String(60), nullable=False)  # 密码
    tasks = db.relationship('Task', backref='user', lazy=True)  # 用户与任务的一对多关系
# Task模型类（任务数据）
class Task(db.Model):
    __tablename__ = 'tasks'  # 显式指定表名为tasks
    id = db.Column(db.Integer, primary_key=True)  # 任务ID
    title = db.Column(db.String(100), nullable=False)  # 任务标题
    description = db.Column(db.Text, nullable=True)  # 任务描述
    due_date = db.Column(db.DateTime, nullable=True)  # 任务截止日期
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # 外键，关联用户ID
    priority = db.Column(db.String(10), nullable=False, default='中')  # 任务优先级：高/中/低
    status = db.Column(db.String(20), nullable=False, default='todo')  # 任务状态：todo/doing/done
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)  # 任务创建时间
# Flask-Login回调函数（flask用户登陆代码）
@login_manager.user_loader
def load_user(user_id):
    # 添加输入验证和异常处理，防止无效user_id导致应用崩溃
    if user_id is None:
        return None
    try:
        return User.query.get(int(user_id)) or None  # 根据用户ID加载用户对象，如果不存在则返回None
    except (ValueError, TypeError):
        # 如果user_id无法转换为整数，安全地返回None
        return None

# ==================== 【未来扩展点】 ====================
# AI模块 - 可在此处增加 ai_priority、ai_suggestion 等字段
# 移动端锁屏提醒 - 可在此处增加 reminder_time、push_token 等字段
# ====================================================