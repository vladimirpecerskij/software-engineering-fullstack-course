"""Модуль 8 (гл. 10): Сценарий нагрузочного тестирования Locust для NLP-сервиса."""
from locust import HttpUser, between, task

class NLPServiceUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task
    def predict_sentiment(self):
        self.client.post(
            "/predict",
            json={"text": "Fast and reliable microservices architecture"},
        )
