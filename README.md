# E-commerce API & Web Client

**Tác giả:** Nguyễn Đăng Hoàng Định - 22127069

## Features Highlight

- FastAPI cho backend RESTful API.
- SQLite cho cơ sở dữ liệu cục bộ.
- SQLAlchemy cho ORM và quản lý model.
- React cho giao diện web client.
- Vite cho môi trường phát triển frontend nhanh.
- Dependency Injection cho tầng truy cập dữ liệu.
- Idempotency cho thao tác tạo đơn hàng.
- RFC 7807 Exception Handling cho chuẩn hóa lỗi API.
- Versioning theo URL path (`/api/v1`, `/api/v2`).
- Locust Load Testing để đo hiệu năng hệ thống.

## Prerequisites

- Python 3.10+
- Node.js 18+

## Backend Setup (FastAPI)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed_data.py
uvicorn app.main:app --reload
```

## Frontend Setup (React)

```bash
cd frontend
npm install
npm run dev
```

## Load Testing (Locust)

Khởi chạy backend Flask đối chứng:

```bash
python flask_app.py
```

Khởi chạy kịch bản Locust:

```bash
locust -f locustfile.py
```