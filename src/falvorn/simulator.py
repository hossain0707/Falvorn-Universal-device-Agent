"""Deterministic simulator; no access to real devices."""
from .core import Action

class Simulator:
    def __init__(self, installed=()):
        self.installed = set(installed)
        self.foreground = None

    def execute(self, action: Action) -> bool:
        app, kind = action.app, action.kind
        if kind == "install":
            self.installed.add(app)
            return app in self.installed
        if kind == "remove":
            if app not in self.installed:
                return False
            self.installed.remove(app)
            if self.foreground == app:
                self.foreground = None
            return app not in self.installed
        if kind == "launch":
            if app not in self.installed:
                return False
            self.foreground = app
            return self.foreground == app
        if kind == "observe":
            return app in self.installed and self.foreground == app
        # Unsupported operations must not report success.
        return False
