# Có bản vá mới (nginx.org/en/security_advisories.html) thì đổi số ở đây rồi triển khai lại
FROM nginx:1.30.9-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
# cấu hình sai thì dừng ngay ở bước dựng, bản đang chạy giữ nguyên
RUN nginx -t
COPY site /usr/share/nginx/html
RUN chmod -R a+rX /usr/share/nginx/html
EXPOSE 3000
