from unittest.mock import Mock, patch
from urllib.parse import urlencode

from tornado.testing import AsyncHTTPTestCase

import main


class HospitalTests(AsyncHTTPTestCase):
    def get_app(self):
        self.db = Mock()
        replacement = patch.object(main, "r", self.db)
        replacement.start()
        self.addCleanup(replacement.stop)
        return main.make_app()

    def test_home(self):
        response = self.fetch("/")
        self.assertEqual(response.code, 200)
        self.assertIn(b"Redis lab", response.body)

    def test_empty_name(self):
        data = urlencode({"name": "", "address": "A", "beds_number": 4, "phone": "123"})
        response = self.fetch("/hospital", method="POST", body=data)
        self.assertEqual(response.code, 400)
        self.db.hset.assert_not_called()

    def test_create(self):
        self.db.get.return_value = b"1"
        self.db.hset.return_value = 1
        data = urlencode({"name": "Demo", "address": "A", "beds_number": 4, "phone": "123"})
        response = self.fetch("/hospital", method="POST", body=data)
        self.assertEqual(response.code, 200)
        self.db.hset.assert_any_call("hospital:1", "name", "Demo")
        self.db.incr.assert_called_once_with("hospital:autoID")

    def test_existing_database(self):
        self.db.get.return_value = b"1"
        main.init_db()
        self.db.set.assert_not_called()
