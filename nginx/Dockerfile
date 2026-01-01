FROM nginx:1.25-alpine
RUN apk add --no-cache curl
RUN mkdir -p /etc/nginx/conf.d && \
    echo "server 127.0.0.1:8001;" > /etc/nginx/conf.d/active_backend.conf
COPY nginx.conf /etc/nginx/nginx.conf