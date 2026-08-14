
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app.models import Task
from app import db
from datetime import datetime

# 创建主功能蓝图
main = Blueprint('main', __name__)

@main.route('/')
@main.route('/dashboard')
@login_required
def dashboard():
    """仪表板页面 - 显示用户任务概览"""
    # 获取用户的任务统计
    total_tasks = Task.query.filter_by(user_id=current_user.id).count()
    todo_tasks = Task.query.filter_by(user_id=current_user.id, status='todo').count()
    doing_tasks = Task.query.filter_by(user_id=current_user.id, status='doing').count()
    done_tasks = Task.query.filter_by(user_id=current_user.id, status='done').count()
    
    # 获取最近的任务（按创建时间倒序）
    recent_tasks = Task.query.filter_by(user_id=current_user.id)\
        .order_by(Task.created_at.desc())\
        .limit(5)\
        .all()
    
    return render_template('main/dashboard.html', 
                         total_tasks=total_tasks,
                         todo_tasks=todo_tasks,
                         doing_tasks=doing_tasks,
                         done_tasks=done_tasks,
                         recent_tasks=recent_tasks)

@main.route('/tasks')
@login_required
def tasks():
    """任务列表页面 - 显示所有任务"""
    # 获取筛选参数
    status_filter = request.args.get('status', 'all')
    priority_filter = request.args.get('priority', 'all')
    
    # 构建查询
    query = Task.query.filter_by(user_id=current_user.id)
    
    # 应用状态筛选
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    # 应用优先级筛选  
    if priority_filter != 'all':
        query = query.filter_by(priority=priority_filter)
    
    # 按创建时间倒序排列
    tasks_list = query.order_by(Task.created_at.desc()).all()
    
    return render_template('main/tasks.html', 
                         tasks=tasks_list,
                         status_filter=status_filter,
                         priority_filter=priority_filter)

@main.route('/task/new', methods=['GET', 'POST'])
@login_required
def create_task():
    """创建新任务"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority', '中')
        due_date_str = request.form.get('due_date')
        
        # 验证必填字段
        if not title:
            flash('任务标题是必填项', 'error')
            return render_template('main/task_form.html', task=None)
        
        # 处理截止日期
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
            except ValueError:
                flash('截止日期格式无效，请使用 YYYY-MM-DD 格式', 'error')
                return render_template('main/task_form.html', task=None)
        
        # 创建新任务
        new_task = Task(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            user_id=current_user.id
        )
        
        try:
            db.session.add(new_task)
            db.session.commit()
            flash('任务创建成功！', 'success')
            return redirect(url_for('main.tasks'))
        except Exception as e:
            db.session.rollback()
            flash('创建任务时发生错误，请稍后重试', 'error')
            return render_template('main/task_form.html', task=None)
    
    # GET 请求：显示创建表单
    return render_template('main/task_form.html', task=None)

@main.route('/task/<int:task_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_task(task_id):
    """编辑任务"""
    # 获取任务并验证所有权
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority')
        status = request.form.get('status')
        due_date_str = request.form.get('due_date')
        
        # 验证必填字段
        if not title:
            flash('任务标题是必填项', 'error')
            return render_template('main/task_form.html', task=task)
        
        # 更新任务信息
        task.title = title
        task.description = description
        task.priority = priority
        task.status = status
        
        # 处理截止日期
        if due_date_str:
            try:
                task.due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
            except ValueError:
                flash('截止日期格式无效，请使用 YYYY-MM-DD 格式', 'error')
                return render_template('main/task_form.html', task=task)
        else:
            task.due_date = None
        
        try:
            db.session.commit()
            flash('任务更新成功！', 'success')
            return redirect(url_for('main.tasks'))
        except Exception as e:
            db.session.rollback()
            flash('更新任务时发生错误，请稍后重试', 'error')
            return render_template('main/task_form.html', task=task)
    
    # GET 请求：显示编辑表单
    return render_template('main/task_form.html', task=task)

@main.route('/task/<int:task_id>/delete', methods=['POST'])
@login_required
def delete_task(task_id):
    """删除任务"""
    # 获取任务并验证所有权
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(task)
        db.session.commit()
        flash('任务删除成功！', 'success')
    except Exception as e:
        db.session.rollback()
        flash('删除任务时发生错误，请稍后重试', 'error')
    
    return redirect(url_for('main.tasks'))

@main.route('/task/<int:task_id>/status', methods=['POST'])
@login_required
def update_task_status(task_id):
    """更新任务状态（用于快速切换状态）"""
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    
    new_status = request.form.get('status')
    if new_status in ['todo', 'doing', 'done']:
        task.status = new_status
        try:
            db.session.commit()
            return jsonify({'success': True})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': '更新状态失败'})
    
    return jsonify({'success': False, 'error': '无效的状态值'})