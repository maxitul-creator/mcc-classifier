# MCC Classifier ML Service

Сервис для предсказания MCC-кода (категории магазина) на основе текстового описания транзакции.

## Стек
- Python, FastAPI, Scikit-learn, Pandas
- Docker

## Как запустить
1. Соберите образ: `docker build -t mcc-service .`
2. Запустите контейнер: `docker run -p 8080:8080 mcc-service`
3. Откройте Swagger: `http://localhost:8080/docs`

## Модель
Используется Pipeline (TF-IDF + LogisticRegression).
