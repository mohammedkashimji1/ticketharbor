import unittest
from app.translation import translate


class Fake:
    def __init__(self, result):
        self.result = result

    async def post(self, url, json):
        self.payload = json
        return self

    def raise_for_status(self):
        pass

    def json(self):
        return {"message": {"content": self.result}}


class Translations(unittest.IsolatedAsyncioTestCase):
    async def test_language_and_citation(self):
        f = Fake("नमस्ते [KB-12]")
        self.assertEqual(await translate(f,"http://localhost","demo","Hello [KB-12]","hi"), f.result)
        self.assertIn("Hindi", f.payload["messages"][0]["content"])

    async def test_reject_bad_output(self):
        for text in ("", "wrong [KB-03]", "x"*6001):
            with self.assertRaises(ValueError):
                await translate(Fake(text),"http://localhost","demo","See [KB-12]","en")
