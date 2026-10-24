from locust import HttpUser, TaskSet, task
from splent_framework.environment.host import get_host_for_locust_testing


class UVLBehavior(TaskSet):
    @task(3)
    def auth_status(self):
        # flamapyIDE asks it before every save: a 401 for a visitor.
        with self.client.get("/api/v1/auth/status", catch_response=True) as response:
            if response.status_code in (200, 401):
                response.success()
            else:
                response.failure(f"auth status returned {response.status_code}")

    @task(2)
    def glencoe(self):
        self.client.get("/flamapy/to_glencoe/1", name="/flamapy/to_glencoe/[id]")

    @task
    def latex(self):
        self.client.get("/hubfile/to_latex/1", name="/hubfile/to_latex/[id]")


class UVLUser(HttpUser):
    tasks = [UVLBehavior]
    min_wait = 5000
    max_wait = 9000
    host = get_host_for_locust_testing()
