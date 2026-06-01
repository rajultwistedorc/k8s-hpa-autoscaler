from locust import HttpUser, task, between


class FlaskAppUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(3)
    def health(self):
        self.client.get("/health")

    @task(2)
    def index(self):
        self.client.get("/")

    @task(5)
    def load(self):
        self.client.get("/load")
