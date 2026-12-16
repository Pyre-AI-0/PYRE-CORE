import unittest

from lifecycle import (
    ApprovalRequired,
    CompactHandoff,
    ContextState,
    EventState,
    InvalidTransition,
    NoEligibleWorker,
    PrivacyTier,
    Registry,
    RuntimeState,
    TaskRequirements,
    WorkerSpec,
    WorkerStatus,
    choose_worker,
)


def spec(
    worker_id: str,
    *,
    tiers: frozenset[PrivacyTier] = frozenset({PrivacyTier.T1}),
    capabilities: frozenset[str] = frozenset({"summarize"}),
    quality: float = 0.8,
    quota: int = 100,
    cost: float = 0.0,
    latency: float = 100.0,
) -> WorkerSpec:
    return WorkerSpec(
        worker_id=worker_id,
        provider_id=f"provider-{worker_id}",
        model_id=f"model-{worker_id}",
        capabilities=capabilities,
        eligible_tiers=tiers,
        quality_score=quality,
        remaining_quota=quota,
        estimated_cost=cost,
        latency_ms=latency,
    )


def handoff(step: int = 1) -> CompactHandoff:
    return CompactHandoff(
        pointer="https://example.invalid/task",
        e=EventState("task-1", step, ("task.md",), "Continue from the referenced task."),
        c=ContextState("context-1", "30d", "pointer", "Minimal approved context"),
        r=RuntimeState("core", 1, "handoff", 0),
    )


class LifecycleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = Registry()
        self.registry.hire(spec("worker-a"))

    def test_worker_lifecycle(self) -> None:
        self.assertEqual(self.registry.get("worker-a").status, WorkerStatus.HIRED)
        self.assertEqual(self.registry.start("worker-a").status, WorkerStatus.RUNNING)
        self.assertEqual(self.registry.pause("worker-a").status, WorkerStatus.PAUSED)
        self.assertEqual(self.registry.start("worker-a").status, WorkerStatus.RUNNING)
        self.assertEqual(
            self.registry.fire("worker-a", approved=True).status, WorkerStatus.FIRED
        )

    def test_start_pause_and_fire_are_idempotent(self) -> None:
        running = self.registry.start("worker-a")
        self.assertIs(self.registry.start("worker-a"), running)
        paused = self.registry.pause("worker-a")
        self.assertIs(self.registry.pause("worker-a"), paused)
        fired = self.registry.fire("worker-a", approved=True)
        self.assertIs(self.registry.fire("worker-a", approved=False), fired)

    def test_rejects_invalid_transitions_and_duplicate_hire(self) -> None:
        with self.assertRaises(InvalidTransition):
            self.registry.pause("worker-a")
        with self.assertRaisesRegex(ValueError, "worker already exists"):
            self.registry.hire(spec("worker-a"))
        self.registry.fire("worker-a", approved=True)
        with self.assertRaises(InvalidTransition):
            self.registry.start("worker-a")

    def test_fire_requires_approval(self) -> None:
        with self.assertRaises(ApprovalRequired):
            self.registry.fire("worker-a", approved=False)
        self.assertEqual(self.registry.get("worker-a").status, WorkerStatus.HIRED)

    def test_new_handoff_obeys_step_and_compactness_limits(self) -> None:
        with self.assertRaisesRegex(ValueError, "step from 1 through 5"):
            handoff(step=11)
        with self.assertRaisesRegex(ValueError, "at most 200"):
            EventState("task-1", 1, ("task.md",), "x" * 201)
        with self.assertRaisesRegex(ValueError, "at most 120"):
            ContextState("context-1", "30d", "pointer", "x" * 121)

    def test_transfer_requires_approval_and_eligible_running_destination(self) -> None:
        self.registry.start("worker-a")
        self.registry.hire(spec("worker-b"))
        task = TaskRequirements("summarize", PrivacyTier.T1)
        with self.assertRaises(ApprovalRequired):
            self.registry.transfer("worker-a", "worker-b", task, handoff(), approved=False)
        self.registry.start("worker-b")
        record = self.registry.transfer(
            "worker-a", "worker-b", task, handoff(), approved=True
        )
        self.assertEqual(record.source_worker_id, "worker-a")
        self.assertEqual(record.destination_worker_id, "worker-b")
        self.assertEqual(self.registry.get("worker-a").status, WorkerStatus.RUNNING)
        self.assertEqual(self.registry.get("worker-b").status, WorkerStatus.RUNNING)

    def test_transfer_rejects_self_and_ineligible_destination(self) -> None:
        self.registry.start("worker-a")
        task = TaskRequirements("summarize", PrivacyTier.T1)
        with self.assertRaises(InvalidTransition):
            self.registry.transfer("worker-a", "worker-a", task, handoff(), approved=True)
        self.registry.hire(spec("worker-b", tiers=frozenset({PrivacyTier.T0})))
        self.registry.start("worker-b")
        with self.assertRaises(NoEligibleWorker):
            self.registry.transfer("worker-a", "worker-b", task, handoff(), approved=True)

    def test_router_filters_before_ranking(self) -> None:
        registry = Registry()
        registry.hire(spec("best-but-t0", tiers=frozenset({PrivacyTier.T0}), quality=1.0))
        registry.hire(spec("best-but-no-quota", quality=1.0, quota=0))
        registry.hire(spec("runner-up", quality=0.9, quota=20))
        registry.hire(spec("best-eligible", quality=0.95, quota=5))
        for worker in registry.workers():
            registry.start(worker.spec.worker_id)
        selected = choose_worker(
            registry.workers(), TaskRequirements("summarize", PrivacyTier.T1)
        )
        self.assertEqual(selected.spec.worker_id, "best-eligible")

    def test_quota_cost_latency_and_id_are_deterministic_tiebreakers(self) -> None:
        registry = Registry()
        registry.hire(spec("z", quality=0.9, quota=10, cost=0.1, latency=50))
        registry.hire(spec("a", quality=0.9, quota=10, cost=0.1, latency=50))
        registry.hire(spec("more-quota", quality=0.9, quota=20, cost=1.0))
        for worker in registry.workers():
            registry.start(worker.spec.worker_id)
        selected = choose_worker(
            registry.workers(), TaskRequirements("summarize", PrivacyTier.T1)
        )
        self.assertEqual(selected.spec.worker_id, "more-quota")
        without_more_quota = tuple(
            worker for worker in registry.workers() if worker.spec.worker_id != "more-quota"
        )
        self.assertEqual(
            choose_worker(
                without_more_quota, TaskRequirements("summarize", PrivacyTier.T1)
            ).spec.worker_id,
            "a",
        )

    def test_override_cannot_bypass_hard_gates(self) -> None:
        self.registry.start("worker-a")
        with self.assertRaises(NoEligibleWorker):
            choose_worker(
                self.registry.workers(),
                TaskRequirements("summarize", PrivacyTier.T0),
                override_worker_id="worker-a",
            )
        with self.assertRaises(NoEligibleWorker):
            choose_worker(
                self.registry.workers(),
                TaskRequirements("translate", PrivacyTier.T1),
                override_worker_id="worker-a",
            )

    def test_no_eligible_worker_fails_closed(self) -> None:
        with self.assertRaises(NoEligibleWorker):
            choose_worker(
                self.registry.workers(),
                TaskRequirements("summarize", PrivacyTier.T1),
            )


if __name__ == "__main__":
    unittest.main()
