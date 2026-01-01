# 🚀 Application Deployment (Blue / Green)

## 📌 Описание

Данный проект — это production-like инфраструктура для деплоя API-приложения
с использованием **Blue/Green deployment**, **CI/CD**, **NGINX reverse proxy**
и полной интеграцией с системой мониторинга.

Проект развёрнут на **Yandex Cloud VM** и полностью работает в **Docker**.

## 🧱 Архитектура

- FastAPI (application)
- NGINX (reverse proxy, blue/green switch)
- Docker / Docker Compose
- GitLab CI/CD
- Pull-based деплой
- Healthcheck + rollback

## 📁 Структура проекта

```
deploy-app/  
├── app/  
│ ├── main.py # FastAPI приложение  
│ ├── requirements.txt  
│ └── Dockerfile  
├── nginx/  
│ ├── nginx.conf # NGINX + upstream + stub_status  
│ └── Dockerfile  
├── promtail/  
│ └── promtail-config.yml # (опционально, под логи)  
├── tests/  
│ └── test_health.py # healthcheck тест  
├── docker-compose.yml  
├── switch-nginx.sh # Blue/Green switch script  
├── .gitlab-ci.yml # CI/CD pipeline  
└── README.md
```


## 🔁 Blue / Green Deployment

- Всегда существует **2 версии приложения**:
  - `app-blue`
  - `app-green`
- NGINX проксирует трафик **только в активную версию**
- Перед переключением:
  - запускается новый контейнер
  - проверяется `/health`
- При успехе:
  - NGINX reload
  - старая версия удаляется
- При фейле:
  - rollback
  - деплой прерывается

## ⚙️ CI/CD Pipeline

Pipeline в GitLab CI выполняет:

1. Lint / tests
2. Build Docker image
3. Push image в registry
4. Pull-based deploy на VM
5. Blue/Green switch через `switch-nginx.sh`

CI/CD управляет **только приложением**, мониторинг разворачивается отдельно.

## 🩺 Healthcheck

Приложение реализует endpoint:
```
GET /health
```

Используется для:

- деплоя
    
- NGINX
    
- мониторинга
    
- alerting

## 📊 Monitoring (external)

Метрики приложения и NGINX собираются внешним Prometheus:

- `/metrics` (FastAPI)
    
- `nginx stub_status`
    
- container / host metrics
    

## 🧠 Key Features

✔ Zero-downtime deploy  
✔ Rollback on failure  
✔ Production-ready architecture  
✔ Observability-friendly design

## 🚀 Запуск локально

`docker compose up -d`