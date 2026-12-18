from dataclasses import dataclass
from typing import Protocol, Callable

@dataclass(frozen=True)
class Action:
    app: str
    kind: str
    target: str = ""

class Adapter(Protocol):
    def execute(self, action: Action) -> bool: ...

class Engine:
    allowed = frozenset({"launch", "observe", "tap", "scroll", "type", "install", "remove", "update"})
    def __init__(self, adapter: Adapter, apps: set[str], approve: Callable[[Action], bool]):
        self.adapter = adapter
        self.apps = frozenset(apps)
        self.approve = approve
        self.revoked = False
        self.audit: list[tuple[str, str, str]] = []

    def revoke(self):
        self.revoked = True

    def execute(self, action: Action) -> bool:
        if self.revoked or action.app not in self.apps or action.kind not in self.allowed:
            self.audit.append((action.app, action.kind, "denied"))
            return False
        # Require local approval for every mutating action until a verified policy exists.
        if action.kind != "observe" and not self.approve(action):
            self.audit.append((action.app, action.kind, "declined"))
            return False
        if self.revoked:
            return False
        try:
            ok = self.adapter.execute(action) is True
        except Exception:
            ok = False
        self.audit.append((action.app, action.kind, "adapter_success" if ok else "failed"))
        return ok
