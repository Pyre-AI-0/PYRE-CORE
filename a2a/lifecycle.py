"""In-memory A2A lifecycle and routing rules; no provider calls are made."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from enum import Enum
import math
from typing import Protocol


class LifecycleError(ValueError):
    """Base error for invalid A2A registry operations."""


class InvalidTransition(LifecycleError):
    """Raised when a worker cannot make the requested state transition."""


class ApprovalRequired(LifecycleError):
    """Raised when an operation requires explicit human approval."""


class NoEligibleWorker(LifecycleError):
    """Raised when no running worker satisfies every task constraint."""


class TaskConflict(LifecycleError):
    """Raised when a task key is reused for different packet content."""


class TaskExpired(InvalidTransition):
    """Raised when an expired handoff attempts to advance."""


class RevalidationRequired(InvalidTransition):
    """Raised when an expired handoff is renewed without revalidation."""


class PrivacyTier(str, Enum):
    T0 = "T0"
    T1 = "T1"
    T2 = "T2"


class WorkerStatus(str, Enum):
    HIRED = "hired"
    RUNNING = "running"
    PAUSED = "paused"
    FIRED = "fired"


class HandoffStatus(str, Enum):
    DRAFT = "DRAFT"
    OFFERED = "OFFERED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    ACTIVE = "ACTIVE"
    SUBMITTED = "SUBMITTED"
    ACCEPTED = "ACCEPTED"
    EXPIRED = "EXPIRED"
    REVOKED = "REVOKED"


@dataclass(frozen=True)
class HandoffTask:
    task_id: str
    revision: int
    recipient: str
    content: str
    expires_at: datetime

    def __post_init__(self) -> None:
        for field_name in ("task_id", "recipient", "content"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must not be empty")
        if type(self.revision) is not int or self.revision < 1:
            raise ValueError("task revision must be a positive integer")
        _require_utc(self.expires_at, "expires_at")

    @property
    def key(self) -> tuple[str, int, str]:
        return (self.task_id, self.revision, self.recipient)


@dataclass(frozen=True)
class HandoffReceipt:
    task: HandoffTask
    status: HandoffStatus


class TaskLedger:
    """In-memory handoff lifecycle; approval flags are caller-supplied, not auth."""

    def __init__(self) -> None:
        self._receipts: dict[tuple[str, int, str], HandoffReceipt] = {}

    def draft(self, task: HandoffTask, *, now: datetime | None = None) -> HandoffReceipt:
        instant = _utc_now(now)
        existing = self._receipts.get(task.key)
        if existing is not None:
            self._require_same_task(existing, task)
            return self._expire_if_due(existing, instant)
        if task.expires_at <= instant:
            raise TaskExpired("task expiry must be in the future")
        receipt = HandoffReceipt(task=task, status=HandoffStatus.DRAFT)
        self._receipts[task.key] = receipt
        return receipt

    def offer(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        key = (task_id, revision, recipient)
        receipt = self._expire_if_due(self._get(key), now)
        if receipt.status is not HandoffStatus.DRAFT:
            return receipt
        return self._replace(receipt, HandoffStatus.OFFERED)

    def acknowledge(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        receipt = self._expire_if_due(self._get((task_id, revision, recipient)), now)
        if receipt.status is HandoffStatus.EXPIRED:
            raise TaskExpired("expired handoff requires approved renewal")
        if receipt.status in (
            HandoffStatus.ACKNOWLEDGED,
            HandoffStatus.ACTIVE,
            HandoffStatus.SUBMITTED,
            HandoffStatus.ACCEPTED,
        ):
            return receipt
        if receipt.status is not HandoffStatus.OFFERED:
            raise InvalidTransition("only an offered task can be acknowledged")
        return self._replace(receipt, HandoffStatus.ACKNOWLEDGED)

    def activate(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        approved: bool,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        if approved is not True:
            raise ApprovalRequired("activating a handoff requires explicit approval")
        receipt = self._expire_if_due(self._get((task_id, revision, recipient)), now)
        if receipt.status is HandoffStatus.EXPIRED:
            raise TaskExpired("expired handoff requires approved renewal")
        if receipt.status in (
            HandoffStatus.ACTIVE,
            HandoffStatus.SUBMITTED,
            HandoffStatus.ACCEPTED,
        ):
            return receipt
        if receipt.status is not HandoffStatus.ACKNOWLEDGED:
            raise InvalidTransition("only an acknowledged task can be activated")
        return self._replace(receipt, HandoffStatus.ACTIVE)

    def submit(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        receipt = self._expire_if_due(self._get((task_id, revision, recipient)), now)
        if receipt.status is HandoffStatus.EXPIRED:
            raise TaskExpired("expired handoff requires approved renewal")
        if receipt.status in (HandoffStatus.SUBMITTED, HandoffStatus.ACCEPTED):
            return receipt
        if receipt.status is not HandoffStatus.ACTIVE:
            raise InvalidTransition("only an active task can be submitted")
        return self._replace(receipt, HandoffStatus.SUBMITTED)

    def accept(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        approved: bool,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        if approved is not True:
            raise ApprovalRequired("accepting a handoff requires human approval")
        receipt = self._expire_if_due(self._get((task_id, revision, recipient)), now)
        if receipt.status is HandoffStatus.EXPIRED:
            raise TaskExpired("expired handoff requires approved renewal")
        if receipt.status is HandoffStatus.ACCEPTED:
            return receipt
        if receipt.status is not HandoffStatus.SUBMITTED:
            raise InvalidTransition("only a submitted task can be accepted")
        return self._replace(receipt, HandoffStatus.ACCEPTED)

    def revoke(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        approved: bool,
    ) -> HandoffReceipt:
        if approved is not True:
            raise ApprovalRequired("revoking a handoff requires explicit approval")
        receipt = self._get((task_id, revision, recipient))
        if receipt.status is HandoffStatus.REVOKED:
            return receipt
        if receipt.status is HandoffStatus.ACCEPTED:
            raise InvalidTransition("an accepted task cannot be revoked")
        return self._replace(receipt, HandoffStatus.REVOKED)

    def renew(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        expires_at: datetime,
        *,
        revalidated: bool,
        approved: bool,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        if revalidated is not True:
            raise RevalidationRequired("renewal requires task revalidation")
        if approved is not True:
            raise ApprovalRequired("renewing a handoff requires explicit approval")
        instant = _utc_now(now)
        _require_utc(expires_at, "expires_at")
        receipt = self._expire_if_due(
            self._get((task_id, revision, recipient)), instant
        )
        if receipt.status is HandoffStatus.OFFERED and receipt.task.expires_at == expires_at:
            return receipt
        if receipt.status is not HandoffStatus.EXPIRED:
            raise InvalidTransition("only an expired task can be renewed")
        if expires_at <= instant or expires_at <= receipt.task.expires_at:
            raise ValueError("renewed expiry must extend into the future")
        renewed_task = replace(receipt.task, expires_at=expires_at)
        renewed = HandoffReceipt(task=renewed_task, status=HandoffStatus.OFFERED)
        self._receipts[renewed_task.key] = renewed
        return renewed

    def get(
        self,
        task_id: str,
        revision: int,
        recipient: str,
        *,
        now: datetime | None = None,
    ) -> HandoffReceipt:
        return self._expire_if_due(
            self._get((task_id, revision, recipient)), now
        )

    def _get(self, key: tuple[str, int, str]) -> HandoffReceipt:
        try:
            return self._receipts[key]
        except KeyError as error:
            raise LifecycleError(f"unknown handoff task: {key}") from error

    def _expire_if_due(
        self, receipt: HandoffReceipt, now: datetime | None
    ) -> HandoffReceipt:
        instant = _utc_now(now)
        if (
            receipt.status
            in (
                HandoffStatus.DRAFT,
                HandoffStatus.OFFERED,
                HandoffStatus.ACKNOWLEDGED,
                HandoffStatus.ACTIVE,
                HandoffStatus.SUBMITTED,
            )
            and instant >= receipt.task.expires_at
        ):
            receipt = self._replace(receipt, HandoffStatus.EXPIRED)
        return receipt

    def _replace(
        self, receipt: HandoffReceipt, status: HandoffStatus
    ) -> HandoffReceipt:
        updated = replace(receipt, status=status)
        self._receipts[receipt.task.key] = updated
        return updated

    @staticmethod
    def _require_same_task(existing: HandoffReceipt, task: HandoffTask) -> None:
        if existing.task != task:
            raise TaskConflict(
                "task key already exists with different content or expiry; "
                "use a new revision or approved renewal"
            )


@dataclass(frozen=True)
class WorkerSpec:
    worker_id: str
    provider_id: str
    model_id: str
    capabilities: frozenset[str]
    eligible_tiers: frozenset[PrivacyTier]
    quality_score: float
    remaining_quota: int
    estimated_cost: float
    latency_ms: float

    def __post_init__(self) -> None:
        for field_name in ("worker_id", "provider_id", "model_id"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must not be empty")

        capabilities = frozenset(
            capability.strip()
            for capability in self.capabilities
            if capability.strip()
        )
        if not capabilities:
            raise ValueError("at least one non-empty capability is required")
        object.__setattr__(self, "capabilities", capabilities)

        tiers = frozenset(PrivacyTier(tier) for tier in self.eligible_tiers)
        if not tiers:
            raise ValueError("at least one explicitly eligible privacy tier is required")
        object.__setattr__(self, "eligible_tiers", tiers)

        if not math.isfinite(self.quality_score) or not 0 <= self.quality_score <= 1:
            raise ValueError("quality_score must be finite and between 0 and 1")
        if type(self.remaining_quota) is not int or self.remaining_quota < 0:
            raise ValueError("remaining_quota must be a non-negative integer")
        if not math.isfinite(self.estimated_cost) or self.estimated_cost < 0:
            raise ValueError("estimated_cost must be finite and non-negative")
        if not math.isfinite(self.latency_ms) or self.latency_ms < 0:
            raise ValueError("latency_ms must be finite and non-negative")


@dataclass(frozen=True)
class Worker:
    spec: WorkerSpec
    status: WorkerStatus


@dataclass(frozen=True)
class EventState:
    tid: str
    step: int
    refs: tuple[str, ...]
    delta: str

    def __post_init__(self) -> None:
        if not self.tid.strip():
            raise ValueError("event tid must not be empty")
        if type(self.step) is not int or not 1 <= self.step <= 5:
            raise ValueError("new handoffs must use a step from 1 through 5")
        if not self.refs or any(not ref.strip() for ref in self.refs):
            raise ValueError("event refs must contain non-empty pointers")
        if len(self.delta) > 200:
            raise ValueError("event delta must be at most 200 characters")


@dataclass(frozen=True)
class ContextState:
    cid: str
    ttl: str
    h: str
    summary: str

    def __post_init__(self) -> None:
        if any(not value.strip() for value in (self.cid, self.ttl, self.h)):
            raise ValueError("context cid, ttl, and h must not be empty")
        if len(self.summary) > 120:
            raise ValueError("context summary must be at most 120 characters")


@dataclass(frozen=True)
class RuntimeState:
    pid: str
    lvl: int
    op: str
    cd: int
    cap_s: int = 5
    cap_tin: int = 800
    cap_rty: int = 0

    def __post_init__(self) -> None:
        if not self.pid.strip() or not self.op.strip():
            raise ValueError("runtime pid and op must not be empty")
        if type(self.lvl) is not int or self.lvl < 0:
            raise ValueError("runtime lvl must be a non-negative integer")
        if type(self.cd) is not int or self.cd < 0:
            raise ValueError("runtime cd must be a non-negative integer")
        if (self.cap_s, self.cap_tin, self.cap_rty) != (5, 800, 0):
            raise ValueError("runtime cap must remain s=5, tin=800, rty=0")


@dataclass(frozen=True)
class CompactHandoff:
    pointer: str
    e: EventState
    c: ContextState
    r: RuntimeState

    def __post_init__(self) -> None:
        if not self.pointer.strip():
            raise ValueError("handoff pointer must not be empty")


@dataclass(frozen=True)
class TaskRequirements:
    capability: str
    data_tier: PrivacyTier

    def __post_init__(self) -> None:
        if not self.capability.strip():
            raise ValueError("task capability must not be empty")
        object.__setattr__(self, "data_tier", PrivacyTier(self.data_tier))


@dataclass(frozen=True)
class TransferRecord:
    source_worker_id: str
    destination_worker_id: str
    handoff: CompactHandoff


class ProviderAdapter(Protocol):
    """Port for a future adapter; this MVP intentionally provides no implementation."""

    provider_id: str

    def submit_handoff(self, model_id: str, handoff: CompactHandoff) -> str:
        """Submit only an approved compact handoff and return a remote reference."""
        ...


class Registry:
    """In-memory registry; hire/fire do not provision or revoke external accounts."""

    def __init__(self) -> None:
        self._workers: dict[str, Worker] = {}

    def hire(self, spec: WorkerSpec) -> Worker:
        if spec.worker_id in self._workers:
            raise LifecycleError(f"worker already exists: {spec.worker_id}")
        worker = Worker(spec=spec, status=WorkerStatus.HIRED)
        self._workers[spec.worker_id] = worker
        return worker

    def get(self, worker_id: str) -> Worker:
        try:
            return self._workers[worker_id]
        except KeyError as error:
            raise LifecycleError(f"unknown worker: {worker_id}") from error

    def workers(self) -> tuple[Worker, ...]:
        return tuple(self._workers.values())

    def start(self, worker_id: str) -> Worker:
        worker = self.get(worker_id)
        if worker.status is WorkerStatus.RUNNING:
            return worker
        if worker.status not in (WorkerStatus.HIRED, WorkerStatus.PAUSED):
            raise InvalidTransition(f"cannot start a {worker.status.value} worker")
        return self._replace_status(worker, WorkerStatus.RUNNING)

    def pause(self, worker_id: str) -> Worker:
        worker = self.get(worker_id)
        if worker.status is WorkerStatus.PAUSED:
            return worker
        if worker.status is not WorkerStatus.RUNNING:
            raise InvalidTransition(f"cannot pause a {worker.status.value} worker")
        return self._replace_status(worker, WorkerStatus.PAUSED)

    def fire(self, worker_id: str, *, approved: bool) -> Worker:
        worker = self.get(worker_id)
        if worker.status is WorkerStatus.FIRED:
            return worker
        if approved is not True:
            raise ApprovalRequired("firing a worker requires explicit approval")
        return self._replace_status(worker, WorkerStatus.FIRED)

    def transfer(
        self,
        source_worker_id: str,
        destination_worker_id: str,
        task: TaskRequirements,
        handoff: CompactHandoff,
        *,
        approved: bool,
    ) -> TransferRecord:
        if approved is not True:
            raise ApprovalRequired("transferring work requires explicit approval")
        if source_worker_id == destination_worker_id:
            raise InvalidTransition("source and destination workers must differ")

        source = self.get(source_worker_id)
        destination = self.get(destination_worker_id)
        if source.status is not WorkerStatus.RUNNING:
            raise InvalidTransition("source worker must be running")
        if not _is_eligible(destination, task):
            raise NoEligibleWorker(
                "destination must be running, capable, privacy-eligible, and have quota"
            )
        return TransferRecord(source_worker_id, destination_worker_id, handoff)

    def _replace_status(self, worker: Worker, status: WorkerStatus) -> Worker:
        updated = Worker(spec=worker.spec, status=status)
        self._workers[worker.spec.worker_id] = updated
        return updated


def choose_worker(
    workers: tuple[Worker, ...],
    task: TaskRequirements,
    *,
    override_worker_id: str | None = None,
) -> Worker:
    """Select by quality, quota, cost, latency, then stable ID after hard gates."""
    eligible = [worker for worker in workers if _is_eligible(worker, task)]
    if override_worker_id is not None:
        for worker in eligible:
            if worker.spec.worker_id == override_worker_id:
                return worker
        raise NoEligibleWorker("override cannot bypass worker eligibility gates")
    if not eligible:
        raise NoEligibleWorker("no worker satisfies all task and privacy constraints")
    return min(
        eligible,
        key=lambda worker: (
            -worker.spec.quality_score,
            -worker.spec.remaining_quota,
            worker.spec.estimated_cost,
            worker.spec.latency_ms,
            worker.spec.worker_id,
        ),
    )


def _is_eligible(worker: Worker, task: TaskRequirements) -> bool:
    spec = worker.spec
    return (
        worker.status is WorkerStatus.RUNNING
        and task.capability in spec.capabilities
        and task.data_tier in spec.eligible_tiers
        and spec.remaining_quota > 0
    )


def _require_utc(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime) or value.tzinfo is None:
        raise ValueError(f"{field_name} must be a timezone-aware UTC datetime")
    if value.utcoffset() != timedelta(0):
        raise ValueError(f"{field_name} must be UTC")


def _utc_now(value: datetime | None) -> datetime:
    instant = datetime.now(timezone.utc) if value is None else value
    _require_utc(instant, "now")
    return instant
