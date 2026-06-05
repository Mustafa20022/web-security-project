# ============================================
# Apache Load Balancer - Dockerfile
# ============================================

FROM httpd:2.4

LABEL maintainer="OS2-Project"
LABEL description="Apache Load Balancer with SSL"

# إنشاء مجلد SSL داخل الـ container
RUN mkdir -p /usr/local/apache2/conf/ssl

# نسخ ملف الإعداد فقط
# شهادات SSL ستُمرَّر عبر Docker Volume في Compose
COPY httpd.conf /usr/local/apache2/conf/httpd.conf

EXPOSE 80
EXPOSE 443
