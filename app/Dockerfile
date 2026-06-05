# ============================================
# Web Security Project - Dockerfile
# University of Damascus - OS2 Final Project
# ============================================

# ─────────────────────────────────────────
# Layer 1: Base Image
# ─────────────────────────────────────────
FROM python:3.11-slim

# ─────────────────────────────────────────
# Layer 2: Metadata
# ─────────────────────────────────────────
LABEL maintainer="OS2-Project"
LABEL description="Flask Web App for OS2 Final Project"
LABEL version="1.0"

# ─────────────────────────────────────────
# Layer 3: Environment Variables
# ─────────────────────────────────────────
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production

# ─────────────────────────────────────────
# Layer 4: Working Directory
# ─────────────────────────────────────────
WORKDIR /app

# ─────────────────────────────────────────
# Layer 5: Install Dependencies
# نسخ requirements أولاً (Cache Optimization)
# ─────────────────────────────────────────
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ─────────────────────────────────────────
# Layer 6: Copy Application Code
# ─────────────────────────────────────────
COPY app.py .

# ─────────────────────────────────────────
# Layer 7: Security - Non-root User
# ─────────────────────────────────────────
RUN addgroup --system appgroup && \
    adduser --system --ingroup appgroup appuser

RUN chown -R appuser:appgroup /app

USER appuser

# ─────────────────────────────────────────
# Layer 8: Expose Port
# ─────────────────────────────────────────
EXPOSE 5000

# ─────────────────────────────────────────
# Layer 9: Health Check
# ─────────────────────────────────────────
HEALTHCHECK --interval=30s \
            --timeout=10s \
            --start-period=5s \
            --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" \
    || exit 1

# ─────────────────────────────────────────
# Layer 10: Start Command
# ─────────────────────────────────────────
CMD ["gunicorn", \
     "--bind", "0.0.0.0:5000", \
     "--workers", "2", \
     "--timeout", "60", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "app:app"]
