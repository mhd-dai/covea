import unittest
from app.main import route


class RouteTests(unittest.TestCase):
    def test_root_ok(self):
        status, payload = route("/")
        self.assertEqual(status, 200)
        self.assertEqual(payload["status"], "ok")

    def test_unknown_404(self):
        self.assertEqual(route("/nope")[0], 404)


if __name__ == "__main__":
    unittest.main()
