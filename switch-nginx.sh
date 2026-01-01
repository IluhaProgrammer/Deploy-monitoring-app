#!/bin/bash

if docker ps --format '{{.Names}}' | grep -q "app_blue"; then
    TARGET="green"
    OLD="blue"
else
    TARGET="blue"
    OLD="green"
fi

echo "Deploying to $TARGET..."

docker pull $IMAGE_NAME

docker run -d \
    --name app_$TARGET \
    --network app_network \
    $IMAGE_NAME

sleep 10
if docker exec nginx curl -s http://app_$TARGET:8000/health | grep "ok"; then

    echo "server app_$TARGET:8000;" | docker exec -i nginx sh -c \
    'cat > /etc/nginx/conf.d/active_backend.conf'
    docker exec nginx nginx -s reload

    docker rm -f app_$OLD || true
    echo "Switch to $TARGET successful"
else
    echo "$TARGET is not healthy! Rollback..."
    docker logs app_$TARGET
    docker rm -f app_$TARGET
    exit 1
fi