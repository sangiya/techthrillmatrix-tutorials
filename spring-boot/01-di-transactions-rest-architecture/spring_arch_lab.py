"""Spring Boot Architecture Lab: Constructor IoC, @Transactional Proxy & ProblemDetail.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field


class IoCContainer:
    """Constructor-injection container with cycle detection."""

    def __init__(self) -> None:
        self._factories: dict[str, tuple[tuple[str, ...], callable]] = {}
        self._singletons: dict[str, object] = {}

    def register(self, name: str, deps: tuple[str, ...], factory) -> None:
        self._factories[name] = (deps, factory)

    def resolve(self, name: str, stack: tuple[str, ...] = ()) -> object:
        if name in stack:
            cycle = " -> ".join([*stack, name])
            raise RuntimeError(f"BeanCurrentlyInCreationException: {cycle}")
        if name in self._singletons:
            return self._singletons[name]
        deps, factory = self._factories[name]
        resolved_deps = [self.resolve(d, (*stack, name)) for d in deps]
        instance = factory(*resolved_deps)
        self._singletons[name] = instance
        return instance


@dataclass
class LedgerDb:
    committed_rows: list[str] = field(default_factory=list)


class TxProxy:
    """Simulates Spring AOP @Transactional proxy wrapping only external calls."""

    def __init__(self, target, db: LedgerDb) -> None:
        self._target = target
        self._db = db

    def execute_in_tx(self, method_name: str, *args):
        snapshot = list(self._db.committed_rows)
        try:
            return getattr(self._target, method_name)(*args)
        except Exception:
            self._db.committed_rows = snapshot  # rollback
            raise


class OrderService:
    def __init__(self, db: LedgerDb, audit_svc=None) -> None:
        self.db = db
        self.audit_svc = audit_svc

    def place_order_self_call_bug(self, order_id: str) -> None:
        # Calling self._write_then_fail bypasses TxProxy (classic Spring @Transactional pitfall)
        self._write_then_fail(order_id)

    def _write_then_fail(self, order_id: str) -> None:
        self.db.committed_rows.append(order_id)
        raise ValueError("payment_declined")


def build_problem_detail(status: int, title: str, detail: str, instance: str) -> dict:
    return {
        "type": f"https://api.techthrill.dev/errors/{status}",
        "title": title,
        "status": status,
        "detail": detail,
        "instance": instance,
    }


if __name__ == "__main__":
    ioc = IoCContainer()
    ioc.register("db", (), LedgerDb)
    ioc.register("orderService", ("db",), lambda db: OrderService(db))
    db = ioc.resolve("db")
    svc = ioc.resolve("orderService")
    proxy = TxProxy(svc, db)

    # 1. Self-invocation inside non-proxied method misses rollback unless outer method is wrapped:
    svc_raw = OrderService(db)
    try:
        svc_raw.place_order_self_call_bug("ord-leaked-1")
    except ValueError:
        pass
    print("db_after_raw_self_call:", db.committed_rows)

    # 2. Calling through AOP TxProxy rolls back cleanly on RuntimeException:
    try:
        proxy.execute_in_tx("_write_then_fail", "ord-rolled-back-2")
    except ValueError:
        pass
    print("db_after_tx_proxy:", db.committed_rows)
    print("rfc7807_error:", build_problem_detail(422, "Unprocessable Entity", "payment_declined", "/orders/ord-rolled-back-2"))
