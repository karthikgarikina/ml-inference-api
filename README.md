# 🚀 Asynchronous ML Inference API

A production-style backend microservice for **asynchronous machine learning inference**, built using **Flask, Celery, RabbitMQ, Redis, and MySQL**, fully containerized with **Docker Compose** and backed by **CI/CD with GitHub Actions**.

This project demonstrates real-world backend patterns used in scalable ML systems:
- Non-blocking APIs
- Distributed rate limiting
- Background task processing
- Persistent task tracking
- Container orchestration

---

## 📌 Objective

Design and implement a robust backend service that:
- Accepts ML inference requests
- Responds immediately without blocking
- Processes inference asynchronously
- Persists results
- Enforces distributed rate limits
- Is production-ready and testable

---

## 🧠 Architecture Overview

Client → Flask API → Redis (Rate Limiting) → RabbitMQ → Celery Worker → MySQL

---

## 🛠️ Tech Stack

- **API**: Flask  
- **Async Tasks**: Celery  
- **Message Broker**: RabbitMQ  
- **Rate Limiting**: Redis  
- **Database**: MySQL  
- **ML Model**: HuggingFace (Sentiment Analysis)  
- **Containerization**: Docker & Docker Compose  
- **CI/CD**: GitHub Actions  
- **Testing**: Pytest  

---

## 🚀 Getting Started

```bash
git clone https://github.com/karthikgarikina/ml-inference-api
cd ml-inference-api
docker compose up --build
```

API available at: `http://localhost:8000`

---

## 🔌 API Endpoints

### GET `/health` 
```
Health check endpoint (service status)
```
### POST `/api/v1/inference`

Request:
```json
{ "text": "this is awesome" }
```

Response:
```json
{ "task_id": "uuid" }
```

### GET `/api/v1/status/{task_id}`

```json
{
  "task_id": "uuid",
  "status": "COMPLETED",
  "result": {
    "sentiment": "POSITIVE",
    "score": 0.95
  }
}
```

---

## ⚡ Rate Limiting

- 5 requests per minute per IP
- Implemented using Redis (distributed-safe)

---

## 🧪 Testing

```bash
docker compose exec api pytest
```

---

## 🔄 CI/CD

GitHub Actions pipeline:
- Runs unit tests
- Builds Docker image on push to `main`

---

## 🐳 Docker & Health Checks

All services are orchestrated via Docker Compose with health checks for:
- API
- Redis
- RabbitMQ
- MySQL

---

## 🧠 ML Notes

- Used a pre-trained HuggingFace sentiment model
- Celery worker runs in `solo` mode for memory safety
- Model is cached after first load

---

## 📦 Environment Variables

See `.env.example`

---

## ✅ Final Status & Conclusion

All requirements have been fully implemented and verified.  
The system is asynchronous, scalable, and production-ready, with passing tests and CI in place.

