# 简事 (Jianshi) - 个人任务管理系统

基于 Flask 框架构建的极简温暖风个人任务管理系统，支持用户认证、任务 CRUD 操作，采用现代化前端设计。

## 功能特性

- ✅ 用户注册、登录、登出
- ✅ 任务创建、编辑、删除
- ✅ 任务状态管理（待办、进行中、已完成）
- ✅ 任务优先级设置（高、中、低）
- ✅ 仪表板数据统计
- ✅ 响应式设计（支持移动端）
- ✅ SQLite 数据库存储

## 技术栈

- **后端框架**: Flask 3.1.3
- **ORM**: SQLAlchemy + Flask-SQLAlchemy
- **用户会话**: Flask-Login
- **前端样式**: Tailwind CSS
- **数据库**: SQLite

## 环境要求

- Python 3.8 或更高版本
- pip 包管理器

## 安装步骤

### 1. 克隆或下载项目

```bash
cd /Users/leo/jianshi_task
```

### 2. 创建虚拟环境（推荐）

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

## 运行项目

### 方式一：使用启动脚本

```bash
python run.py
```

### 方式二：使用环境变量

```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run
```

应用默认运行在：`http://127.0.0.1:5002`

## 项目结构

```
jianshi_task/
├── app/                          # 应用主文件夹
│   ├── __init__.py              # 应用工厂函数
│   ├── models.py                # 数据模型 (User, Task)
│   ├── auth.py                  # 用户认证路由
│   ├── routes.py                # 主功能路由
│   └── templates/               # HTML 模板
│       ├── base.html            # 基础模板
│       ├── auth/                # 认证页面
│       │   ├── login.html
│       │   └── register.html
│       └── main/                # 主功能页面
│           ├── dashboard.html
│           ├── tasks.html
│           └── task_form.html
├── instance/                    # Flask 实例文件夹
│   └── jianshi.db              # SQLite 数据库文件（自动生成）
├── run.py                       # 应用启动入口
├── requirements.txt             # Python 依赖列表
├── README.md                    # 项目说明文档
└── PROJECT_STRUCTURE.md         # 项目结构文档
```

## 使用方法

1. **访问应用**: 打开浏览器访问 `http://127.0.0.1:5002`
2. **注册账号**: 点击"注册"按钮创建新用户
3. **登录系统**: 输入用户名和密码进行登录
4. **创建任务**: 登录后点击"创建新任务"添加任务
5. **管理任务**: 在"我的任务"页面查看、编辑、删除或更新任务状态

## 开发指南

### 开发顺序

按照 [PROJECT_STRUCTURE.md](file:///Users/leo/jianshi_task/PROJECT_STRCTUTE.md) 中的建议顺序进行开发：

1. **第一阶段**：基础架构（models.py, __init__.py, run.py）
2. **第二阶段**：路由和认证（auth.py, routes.py）
3. **第三阶段**：模板页面（HTML 模板）
4. **第四阶段**：测试和优化

### 运行测试

```bash
python run.py
```

然后在浏览器中测试各项功能。

## 配置说明

应用配置文件位于 [app/__init__.py](file:///Users/leo/jianshi_task/app/__init__.py):

```python
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jianshi.db'
```

## 已知限制

- 当前使用开发服务器，生产环境建议使用 Gunicorn 或 uWSGI
- 暂不支持数据库迁移工具
- 密码加密使用 Werkzeug 内置函数

## 未来扩展

参考项目结构文档中的扩展点标注规范。

## 许可

本项目仅供学习和内部使用。

## 联系方式

如有问题，请联系项目维护者。