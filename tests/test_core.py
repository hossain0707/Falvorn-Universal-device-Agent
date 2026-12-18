import unittest
from falvorn.core import Action, Engine

class Fake:
    def execute(self, action):
        return True

class Tests(unittest.TestCase):
    def test_scope(self):
        e=Engine(Fake(), {"demo"}, lambda a: True)
        self.assertFalse(e.execute(Action("other","launch")))
        self.assertTrue(e.execute(Action("demo","launch")))
    def test_revoke(self):
        e=Engine(Fake(), {"demo"}, lambda a: True)
        e.revoke()
        self.assertFalse(e.execute(Action("demo","observe")))
    def test_decline(self):
        e=Engine(Fake(), {"demo"}, lambda a: False)
        self.assertFalse(e.execute(Action("demo","remove")))
    def test_unknown(self):
        e=Engine(Fake(), {"demo"}, lambda a: True)
        self.assertFalse(e.execute(Action("demo","unknown")))
    def test_failure(self):
        class Broken:
            def execute(self, action):
                raise RuntimeError()
        e=Engine(Broken(), {"demo"}, lambda a: True)
        self.assertFalse(e.execute(Action("demo","launch")))

if __name__ == "__main__":
    unittest.main()
