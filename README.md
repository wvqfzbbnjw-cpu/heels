# Heels Dance 付费页面项目

本项目是一个基于 Vue.js 前端 + Django 后端的付费订阅页面。

## 项目结构

```
heels vloger/
├── backend/                 # Django 后端
│   ├── manage.py
│   ├── requirements.txt
│   └── backend/
│       ├── settings.py
│       ├── urls.py
│       ├── wsgi.py
│       └── asgi.py
│
└── frontend/                # Vue.js 前端
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── main.js
        ├── App.vue
        ├── api/
        │   └── index.js
        ├── assets/
        │   └── styles.css
        ├── components/
        │   └── PricingCard.vue
        └── views/
            └── Pricing.vue
```

## 快速开始

### 1. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
cd backend
python manage.py migrate
```

### 3. 启动后端服务

```bash
cd backend
python manage.py runserver
```

后端服务将在 http://localhost:8000 运行

API 端点：
- GET /api/plans/ - 获取所有付费方案
- GET /api/plans/{id}/ - 获取单个方案
- POST /api/subscriptions/ - 创建订阅
- GET /api/subscriptions/?user_id=xxx - 获取用户订阅
- GET /api/faqs/ - 获取常见问题

### 4. 安装前端依赖

```bash
cd frontend
npm install
```

### 5. 启动前端开发服务器

```bash
cd frontend
npm run dev
```

前端服务将在 http://localhost:3000 运行

## 技术栈

### 后端
- Django 4.2+
- Django REST Framework
- SQLite 数据库

### 前端
- Vue 3
- Vite
- Axios
- Font Awesome Icons

## 功能特性

- 三个付费方案：入门版、专业版、尊享版
- 方案对比功能展示
- 在线订阅功能
- 常见问题展示
- 7天无理由退款保障展示
- 响应式设计
- 科技感动画效果

## 部署建议

### 后端部署
1. 使用 Gunicorn 或 uWSGI
2. 配置 Nginx 反向代理
3. 使用 PostgreSQL 数据库
4. 开启 HTTPS

### 前端部署
1. 构建生产版本：`npm run build`
2. 将 dist 目录部署到静态文件服务器
3. 配置 Nginx 支持 SPA
