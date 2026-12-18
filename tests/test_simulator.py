import unittest
from falvorn.core import Action, Engine
from falvorn.simulator import Simulator

class SimulatorTests(unittest.TestCase):
    def test_lifecycle(self):
        s = Simulator()
        e = Engine(s, {"demo"}, lambda a: True)
        self.assertFalse(e.execute(Action("demo", "launch")))
        self.assertTrue(e.execute(Action("demo", "install")))
        self.assertTrue(e.execute(Action("demo", "launch")))
        self.assertTrue(e.execute(Action("demo", "observe")))
        self.assertTrue(e.execute(Action("demo", "remove")))
        self.assertIsNone(s.foreground)
        self.assertFalse(e.execute(Action("demo", "observe")))

    def test_denied_install(self):
        s = Simulator()
        e = Engine(s, {"demo"}, lambda a: False)
        self.assertFalse(e.execute(Action("demo", "install")))
        self.assertEqual(s.installed, set())

    def test_unsupported(self):
        e = Engine(Simulator(["demo"]), {"demo"}, lambda a: True)
        self.assertFalse(e.execute(Action("demo", "tap")))
