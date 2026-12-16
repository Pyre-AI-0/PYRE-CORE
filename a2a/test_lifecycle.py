import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import unittest

from lifecycle import (
    ApprovalRequired,
    CompactHandoff,
    ContextState,
    EventState,
    HandoffStatus,
    HandoffTask,
    InvalidTransition,
    NoEligibleWorker,
    PrivacyTier,
    RevalidationRequired,
    Registry,
    RuntimeState,
    TaskConflict,
    TaskExpired,
    TaskLedger,
    TaskRequirements,
    WorkerSpec,
    WorkerStatus,
    choose_worker,
)

NOW = datetime(2026, 12, 16, 12, 0, tzinfo=timezone.utc)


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


def task_packet(
    *,
    task_id: str = "task-1",
    revision: int = 1,
    recipient: str = "worker-b",
    content: str = "Synthetic public-only task",
    expires_at: datetime | None = None,
) -> HandoffTask:
    return HandoffTask(
        task_id=task_id,
        revision=revision,
        recipient=recipient,
        content=content,
        expires_at=expires_at or NOW + timedelta(hours=1),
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

    def test_persisted_legacy_step_is_preserved(self) -> None:
        state_path = Path(__file__).resolve().parents[1] / "STATE.json"
        state = json.loads(state_path.read_text(encoding="utf-8"))
        self.assertEqual(state["e"]["step"], 11)

    def test_task_ledger_replay_is_idempotent_and_payload_conflicts_fail(self) -> None:
        ledger = TaskLedger()
        packet = task_packet()
        draft = ledger.draft(packet, now=NOW)
        offered = ledger.offer(*packet.key, now=NOW)

        self.assertEqual(draft.status, HandoffStatus.DRAFT)
        self.assertEqual(offered.status, HandoffStatus.OFFERED)
        self.assertIs(ledger.draft(packet, now=NOW), offered)
        self.assertIs(ledger.offer(*packet.key, now=NOW), offered)

        with self.assertRaises(TaskConflict):
            ledger.draft(
                task_packet(content="Changed goal, same revision"),
                now=NOW,
            )

        self.assertEqual(
            ledger.draft(task_packet(revision=2), now=NOW).status,
            HandoffStatus.DRAFT,
        )

    def test_task_ledger_requires_acknowledgment_and_human_acceptance(self) -> None:
        ledger = TaskLedger()
        packet = task_packet()
        ledger.draft(packet, now=NOW)
        ledger.offer(*packet.key, now=NOW)

        with self.assertRaises(InvalidTransition):
            ledger.activate(*packet.key, approved=True, now=NOW)
        acknowledged = ledger.acknowledge(*packet.key, now=NOW)
        self.assertEqual(acknowledged.status, HandoffStatus.ACKNOWLEDGED)

        with self.assertRaises(ApprovalRequired):
            ledger.activate(*packet.key, approved=False, now=NOW)
        with self.assertRaises(ApprovalRequired):
            ledger.activate(*packet.key, approved=1, now=NOW)
        self.assertEqual(ledger.get(*packet.key, now=NOW), acknowledged)

        active = ledger.activate(*packet.key, approved=True, now=NOW)
        submitted = ledger.submit(*packet.key, now=NOW)
        self.assertEqual(active.status, HandoffStatus.ACTIVE)
        self.assertEqual(submitted.status, HandoffStatus.SUBMITTED)
        with self.assertRaises(ApprovalRequired):
            ledger.accept(*packet.key, approved=False, now=NOW)
        self.assertEqual(ledger.get(*packet.key, now=NOW), submitted)

        accepted = ledger.accept(*packet.key, approved=True, now=NOW)
        self.assertEqual(accepted.status, HandoffStatus.ACCEPTED)
        self.assertIs(ledger.accept(*packet.key, approved=True, now=NOW), accepted)
        self.assertIs(ledger.acknowledge(*packet.key, now=NOW), accepted)

    def test_expiry_blocks_work_until_approved_renewal_and_new_ack(self) -> None:
        ledger = TaskLedger()
        expires_at = NOW + timedelta(minutes=1)
        packet = task_packet(expires_at=expires_at)
        ledger.draft(packet, now=NOW)
        ledger.offer(*packet.key, now=NOW)

        with self.assertRaises(TaskExpired):
            ledger.acknowledge(*packet.key, now=expires_at)
        self.assertEqual(
            ledger.get(*packet.key, now=expires_at).status,
            HandoffStatus.EXPIRED,
        )

        with self.assertRaises(ApprovalRequired):
            ledger.renew(
                *packet.key,
                expires_at + timedelta(minutes=10),
                revalidated=True,
                approved=False,
                now=expires_at,
            )
        with self.assertRaises(RevalidationRequired):
            ledger.renew(
                *packet.key,
                expires_at + timedelta(minutes=10),
                revalidated=False,
                approved=True,
                now=expires_at,
            )
        renewed = ledger.renew(
            *packet.key,
            expires_at + timedelta(minutes=10),
            revalidated=True,
            approved=True,
            now=expires_at,
        )
        self.assertEqual(renewed.status, HandoffStatus.OFFERED)
        with self.assertRaises(InvalidTransition):
            ledger.activate(*packet.key, approved=True, now=expires_at)
        ledger.acknowledge(*packet.key, now=expires_at)
        self.assertEqual(
            ledger.activate(*packet.key, approved=True, now=expires_at).status,
            HandoffStatus.ACTIVE,
        )

    def test_expired_draft_cannot_be_offered(self) -> None:
        ledger = TaskLedger()
        packet = task_packet(expires_at=NOW + timedelta(minutes=1))
        ledger.draft(packet, now=NOW)

        expired = ledger.offer(*packet.key, now=packet.expires_at)
        self.assertEqual(expired.status, HandoffStatus.EXPIRED)
        with self.assertRaises(TaskExpired):
            ledger.acknowledge(*packet.key, now=packet.expires_at)

    def test_revocation_blocks_replay_and_advance(self) -> None:
        ledger = TaskLedger()
        packet = task_packet()
        ledger.draft(packet, now=NOW)
        ledger.offer(*packet.key, now=NOW)

        with self.assertRaises(ApprovalRequired):
            ledger.revoke(*packet.key, approved=False)
        revoked = ledger.revoke(*packet.key, approved=True)
        self.assertEqual(revoked.status, HandoffStatus.REVOKED)
        self.assertIs(ledger.offer(*packet.key, now=NOW), revoked)
        with self.assertRaises(InvalidTransition):
            ledger.acknowledge(*packet.key, now=NOW)
        with self.assertRaises(InvalidTransition):
            ledger.renew(
                *packet.key,
                NOW + timedelta(hours=2),
                revalidated=True,
                approved=True,
                now=NOW,
            )

    def test_task_expiry_must_be_explicit_utc(self) -> None:
        with self.assertRaisesRegex(ValueError, "timezone-aware UTC"):
            task_packet(expires_at=datetime(2026, 12, 16, 13, 0))
        with self.assertRaisesRegex(ValueError, "must be UTC"):
            task_packet(
                expires_at=datetime(
                    2026, 12, 16, 13, 0, tzinfo=timezone(timedelta(hours=1))
                )
            )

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
