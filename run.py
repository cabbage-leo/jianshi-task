
from app import create_app

# 创建Flask应用实例
app = create_app()

if __name__ == '__main__':
    # 启动开发服务器，使用不同的端口
    app.run(debug=True, host='127.0.0.1', port=5001)