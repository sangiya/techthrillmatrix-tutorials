import unittest
from docker_intro_helper import check_container_setup

STARTER_DOCKERFILE = """
FROM python:3.11-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
"""


class DockerIntroTests(unittest.TestCase):
    def test_valid_starter_setup_passes(self) -> None:
        res = check_container_setup(STARTER_DOCKERFILE, "docker run -p 8080:8080 my-first-app")
        self.assertTrue(res.has_base_from)
        self.assertTrue(res.has_start_cmd)
        self.assertTrue(res.exposes_port_mapping)
        self.assertTrue(res.ready)

    def test_missing_port_flag_is_flagged(self) -> None:
        res = check_container_setup(STARTER_DOCKERFILE, "docker run my-first-app")
        self.assertFalse(res.exposes_port_mapping)
        self.assertFalse(res.ready)
        self.assertIn("-p port mapping", res.summary)


if __name__ == "__main__":
    unittest.main()
