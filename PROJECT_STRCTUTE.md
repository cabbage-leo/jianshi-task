# 简事 (Jianshi) 项目结构

## 项目概览
- 项目名称：简事 (Jianshi)
- 技术栈：Python + Flask + Flask-SQLAlchemy + Flask-Login + Jinja2 + Tailwind CSS
- 数据库：SQLite
- 设计风格：极简温暖风

## 目录结构

```
jianshi_task/                    # 项目根目录
├── venv/                        # Python虚拟环境（自动生成，不要手动修改）
├── instance/                    # Flask实例文件夹
│   └── jianshi.db              # SQLite数据库文件（运行后自动创建）
│
├── app/                         # 应用主文件夹
│   ├── __init__.py             # 应用工厂函数（核心配置）
│   ├── models.py               # 数据模型定义（User, Task）
│   ├── auth.py                 # 用户认证路由（注册、登录、登出）
│   ├── routes.py               # 主功能路由（Dashboard、任务CRUD）
│   │
│   ├── static/                 # 静态资源文件夹
│   │   ├── css/                # CSS样式文件
│   │   │   └── style.css       # 自定义样式（可选）
│   │   └── js/                 # JavaScript文件
│   │       └── main.js         # 前端交互脚本（可选）
│   │
│   └── templates/              # HTML模板文件夹
│       ├── base.html           # 基础模板（所有页面继承）
│       ├── auth/               # 认证相关页面
│       │   ├── login.html      # 登录页面
│       │   └── register.html   # 注册页面
│       └── main/               # 主功能页面
│           ├── dashboard.html  # Dashboard页面（今日待办）
│           ├── tasks.html      # 全部任务列表页面
│           └── task_form.html  # 新建/编辑任务表单页面
│
├── run.py                       # 应用启动入口
├── requirements.txt             # Python依赖包列表
├── NOTES.md                     # 项目笔记
├── README.md                    # 项目说明文档
└── PROJECT_STRUCTURE.md         # 项目结构文档（本文件）
```

## 文件说明

### 核心Python文件

1. **app/__init__.py** - 应用工厂函数
   - 作用：创建Flask应用实例，初始化数据库和登录管理器
   - 为什么：这是应用的核心配置，负责整合所有组件

2. **app/models.py** - 数据模型
   - 作用：定义User和Task两个数据模型类
   - 为什么：对应数据库表结构，是项目的数据基础

3. **app/auth.py** - 用户认证路由
   - 作用：处理用户注册、登录、登出的业务逻辑
   - 为什么：实现用户身份验证功能

4. **app/routes.py** - 主功能路由
   - 作用：处理Dashboard、任务列表、任务CRUD（增删改查）等路由
   - 为什么：实现任务管理的核心功能

5. **run.py** - 应用启动入口
   - 作用：调用应用工厂函数并启动Flask服务器
   - 为什么：程序的起点，执行 python run.py 启动应用

### HTML模板文件

1. **templates/base.html** - 基础模板
   - 作用：定义页面的通用结构（头部、导航、底部）
   - 为什么：其他模板都继承它，避免重复代码

2. **templates/auth/login.html** - 登录页面
   - 作用：显示登录表单（用户名、密码输入框）
   - 为什么：auth.py的login路由需要渲染此模板

3. **templates/auth/register.html** - 注册页面
   - 作用：显示注册表单（用户名、邮箱、密码输入框）
   - 为什么：auth.py的register路由需要渲染此模板

4. **templates/main/dashboard.html** - Dashboard页面
   - 作用：显示今日待办任务列表
   - 为什么：routes.py的dashboard路由需要渲染此模板

5. **templates/main/tasks.html** - 任务列表页面
   - 作用：显示所有任务的列表
   - 为什么：展示用户的完整任务清单

6. **templates/main/task_form.html** - 任务表单页面
   - 作用：新建或编辑任务的表单
   - 为什么：用于创建新任务和修改现有任务

### 配置文件

1. **requirements.txt** - 依赖包列表
   - 作用：记录项目所需的Python包
   - 为什么：方便在其他环境安装相同的依赖

2. **instance/jianshi.db** - SQLite数据库
   - 作用：存储用户和任务数据
   - 为什么：Flask-SQLAlchemy会自动创建和管理

## 开发顺序建议

### 第一阶段：基础架构
1. 编写 app/models.py - 定义数据模型
2. 编写 app/__init__.py - 创建应用工厂
3. 编写 run.py - 应用启动入口

### 第二阶段：路由和认证
4. 编写 app/auth.py - 用户认证逻辑
5. 编写 app/routes.py - 主功能路由

### 第三阶段：模板页面
6. 编写 templates/base.html - 基础模板
7. 编写 templates/auth/login.html - 登录页面
8. 编写 templates/auth/register.html - 注册页面
9. 编写 templates/main/dashboard.html - Dashboard页面
10. 编写 templates/main/tasks.html - 任务列表页面
11. 编写 templates/main/task_form.html - 任务表单页面

### 第四阶段：测试和优化
12. 测试用户注册、登录功能
13. 测试任务CRUD功能
14. 优化UI样式和用户体验

## 未来扩展点标注规范

在代码中添加未来功能时，使用以下格式：

```python
# ==================== 【未来扩展点】 ====================
# AI模块 - 位置：这里可增加AI相关字段和接口
# 移动端锁屏提醒 - 位置：这里可增加提醒相关字段
# ====================================================
```