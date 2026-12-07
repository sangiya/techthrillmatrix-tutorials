"""Frontend State Batching, Async Fetch Race Conditions & Key Reconciliation Lab.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field


def batched_stale_increment(initial: int, dispatches: int) -> int:
    """Buggy closure pattern: captures initial snapshot across batched dispatches."""
    snapshot = initial
    pending = []
    for _ in range(dispatches):
        pending.append(snapshot + 1)
    return pending[-1] if pending else initial


def batched_functional_increment(initial: int, dispatches: int) -> int:
    """Fix: queue functional updaters prev -> prev + 1 against latest state."""
    state = initial
    for _ in range(dispatches):
        state = (lambda prev: prev + 1)(state)
    return state


@dataclass
class SearchStore:
    latest_seq: int = 0
    results: list[str] = field(default_factory=list)
    aborted_seqs: list[int] = field(default_factory=list)

    def start_query(self) -> int:
        self.latest_seq += 1
        return self.latest_seq

    def receive_unsafe(self, seq: int, items: list[str]) -> bool:
        self.results = list(items)
        return True

    def receive_safe(self, seq: int, items: list[str]) -> bool:
        """Ignore stale responses superseded by a newer request sequence / AbortController."""
        if seq != self.latest_seq:
            self.aborted_seqs.append(seq)
            return False
        self.results = list(items)
        return True


def reconcile_list_edit(items: list[dict], remove_id: str, mode: str = "stable_id") -> list[dict]:
    """Demonstrate why index keys leak input draft state onto the wrong item on delete."""
    if mode == "index":
        old_inputs = {idx: item["draft"] for idx, item in enumerate(items)}
        remaining = [dict(item) for item in items if item["id"] != remove_id]
        for idx, item in enumerate(remaining):
            item["draft"] = old_inputs[idx]
        return remaining

    old_by_id = {item["id"]: item["draft"] for item in items}
    remaining = [dict(item) for item in items if item["id"] != remove_id]
    for item in remaining:
        item["draft"] = old_by_id[item["id"]]
    return remaining


if __name__ == "__main__":
    print("stale_3x_click:", batched_stale_increment(0, 3))
    print("functional_3x_click:", batched_functional_increment(0, 3))

    unsafe_store = SearchStore()
    s1 = unsafe_store.start_query()  # "re" slow 400ms
    s2 = unsafe_store.start_query()  # "react" fast 50ms
    unsafe_store.receive_unsafe(s2, ["react-19", "react-router"])
    unsafe_store.receive_unsafe(s1, ["redis", "regex"])
    print("unsafe_race_final_ui:", unsafe_store.results)

    safe_store = SearchStore()
    g1 = safe_store.start_query()
    g2 = safe_store.start_query()
    safe_store.receive_safe(g2, ["react-19", "react-router"])
    safe_store.receive_safe(g1, ["redis", "regex"])
    print("safe_race_final_ui:", safe_store.results, "aborted:", safe_store.aborted_seqs)

    rows = [
        {"id": "task-a", "draft": "ship api"},
        {"id": "task-b", "draft": "fix css"},
    ]
    print("index_key_delete_a:", reconcile_list_edit(rows, "task-a", mode="index"))
    print("stable_id_delete_a:", reconcile_list_edit(rows, "task-a", mode="stable_id"))
