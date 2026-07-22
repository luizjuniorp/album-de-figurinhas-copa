import unittest

from main import listar_figurinhas


class MainTests(unittest.TestCase):
    def test_lista_deve_incluir_figurinhas_ate_30(self):
        data = listar_figurinhas()
        self.assertEqual(len(data), 30)
        ids = [item["id"] for item in data]
        self.assertEqual(ids, list(range(1, 31)))
        self.assertIn(30, ids)


if __name__ == "__main__":
    unittest.main()
