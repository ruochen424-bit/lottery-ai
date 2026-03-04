import multiprocessing
<<<<<<< HEAD
import os

# Gunicorn 配置文件

port = os.environ.get('PORT', os.environ.get('FLASK_PORT', '5000'))
bind = f"{os.environ.get('FLASK_HOST', '0.0.0.0')}:{port}"
# 限制 worker 数量以防低配容器 OOM，默认使用 2 个 workers
workers = int(os.environ.get('GUNICORN_WORKERS', '2'))
=======

# Gunicorn 配置文件

bind = "0.0.0.0:5000"
workers = multiprocessing.cpu_count() * 2 + 1
>>>>>>> d4b06ed (Initial commit)
worker_class = "gthread"
threads = 4
timeout = 120

# 日志配置
<<<<<<< HEAD
accesslog = "-"
errorlog = "-"
=======
accesslog = "logs/access.log"
errorlog = "logs/error.log"
>>>>>>> d4b06ed (Initial commit)
loglevel = "info"
