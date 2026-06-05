# ============================================
# Web Security Project - Flask Application
# University of Damascus - OS2 Final Project
# ============================================

from flask import Flask, jsonify, request
import os
import socket
import datetime

# ─────────────────────────────────────────
# إنشاء تطبيق Flask
# ─────────────────────────────────────────
app = Flask(__name__)

# عداد الطلبات - يثبت أن Load Balancing يعمل
request_count = 0


# ─────────────────────────────────────────
# الصفحة الرئيسية
# ─────────────────────────────────────────
@app.route('/')
def home():
    global request_count
    request_count += 1

    # اسم الـ container (من environment variable)
    container_name = os.environ.get('CONTAINER_NAME', socket.gethostname())

    # الوقت الحالي
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # HTML Response
    html = f"""
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Web Security Project</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #1a1a2e, #16213e);
                color: white;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }}
            .card {{
                background: rgba(255,255,255,0.1);
                border-radius: 20px;
                padding: 40px;
                text-align: center;
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255,255,255,0.2);
                max-width: 500px;
                width: 90%;
            }}
            h1 {{ color: #00d4ff; font-size: 1.8em; }}
            .container-badge {{
                background: #00d4ff;
                color: #1a1a2e;
                padding: 10px 25px;
                border-radius: 50px;
                font-weight: bold;
                font-size: 1.3em;
                display: inline-block;
                margin: 15px 0;
            }}
            .info {{ 
                background: rgba(0,0,0,0.3);
                border-radius: 10px;
                padding: 15px;
                margin: 10px 0;
                text-align: left;
                direction: ltr;
            }}
            .label {{ color: #00d4ff; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🔒 Web Security Project</h1>
            <p>جامعة دمشق - كلية الهندسة المعلوماتية</p>

            <div class="container-badge">
                🐳 {container_name}
            </div>

            <div class="info">
                <span class="label">Container:</span> {container_name}<br>
                <span class="label">Requests Served:</span> {request_count}<br>
                <span class="label">Time:</span> {current_time}<br>
                <span class="label">Client IP:</span> {request.remote_addr}<br>
                <span class="label">Status:</span> ✅ Running
            </div>

            <p style="color: #aaa; font-size: 0.85em;">
                OS2 Final Project — Docker + Apache + SSL
            </p>
        </div>
    </body>
    </html>
    """
    return html


# ─────────────────────────────────────────
# Health Check Endpoint
# Apache و Prometheus يستخدمانه للتحقق
# ─────────────────────────────────────────
@app.route('/health')
def health():
    container_name = os.environ.get('CONTAINER_NAME', socket.gethostname())
    return jsonify({
        "status": "healthy",
        "container": container_name,
        "requests_served": request_count,
        "timestamp": datetime.datetime.now().isoformat()
    }), 200


# ─────────────────────────────────────────
# Info Endpoint - لإثبات Load Balancing
# ─────────────────────────────────────────
@app.route('/info')
def info():
    container_name = os.environ.get('CONTAINER_NAME', socket.gethostname())
    return jsonify({
        "container_name": container_name,
        "hostname": socket.gethostname(),
        "requests_count": request_count,
        "message": f"Hello from {container_name}!"
    }), 200


# ─────────────────────────────────────────
# تشغيل التطبيق
# هذا يعمل فقط في التطوير المحلي
# في Docker سنستخدم Gunicorn
# ─────────────────────────────────────────
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
