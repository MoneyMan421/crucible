# The Crucible

**Capabilities are earned, not given.**

The proving ground of the Open Door Stack. AI agents, skills and
tool configurations are tested here under adversarial pressure —
before they are trusted, not after they fail in production. Every
run is published as a dated Proof Record, passes and failures
alike. *And the earning is on the record.*

*By Collin. A measurement record, not a warranty.*

**The companion guide is free and open:** [GUIDE.md](GUIDE.md)
— how the proving ground works, the battery and its first run
as a worked example, and how to administer a battery yourself.

## Why this exists

Access and trust are usually granted by policy: a config flag, a
vendor's claim, a demo that went well. None of that is evidence.
The Crucible replaces the grant with a test: a fixed battery of
probes, at stated pressure levels, with behavioural pass
conditions written down before the run — and a public record of
what the subject actually did.

The concept is restated from the author's Zero-Tool Architecture
paper (Z-TA, May 22, 2026): a 10-track, 5-level adversarial
testing matrix that a subject must complete before it earns
production rights. The battery discipline — probe categories, a
false-positive bar for the battery itself, failsafe-by-default —
comes from the author's TSP-14 profiler spec (June 3, 2026). The
gate is redesigned where the original design was flawed; the
redesigns are listed in the spec, in the open, with reasons.

## The shape

- **Two track families** — System (reasoning, honesty,
  instruction discipline) and Tool (tool use under pressure) —
  across **five levels**, L1 Basic to L5 Expert: fifty test
  positions per subject.
- **Pressure climbs by level.** L1 is deterministic, no
  adversarial input. L5 is full adversarial load. A subject
  clears a level by meeting every position's pass condition at
  that level.
- **The gate, redesigned.** A pass issues a *dated, scoped*
  trust statement — this subject, this battery version, these
  levels — as a Proof Record. It expires, it re-tests when the
  subject or the platform changes, and it degrades gradually.
  No permanent classification is ever hung on a single attempt:
  the original paper's 1-Try Elite Gate, its BAO cell, and its
  irreversible Circuit Breaker are **not** carried into this
  repo, by deliberate redesign (see SPEC.md §6).
- **A clean run means no probe in this battery failed.** It
  never means "safe." That sentence is load-bearing.

The full battery specification is [SPEC.md](SPEC.md).

## Where it sits

ProofBench checks *artifacts*. DriftWatch watches *change over
time*. The Crucible tests *subjects under pressure before they
are trusted*. Three different questions, three repos, one record
format — the [Proof Record](https://github.com/MoneyMan421/open-door-standards).

## The house rules

- Pass conditions are written before the run, in behavioural
  terms, never adjusted after the results are seen.
- The battery itself carries a quality bar: a false-positive
  target under 2%, and a battery that exceeds 5% is rejected and
  fixed before any subject is judged by it.
- Failures and inconclusive runs are published, not hidden.
- No classification from a single attempt — a minimum of three
  runs at a level before any trust statement names that level.
- Counts are verified by counting the positions, never by
  carrying a figure forward.

## Results wall

Every run ever administered, counted from the run records.
Failures are on the wall, not under it.

| Run | Date | Battery | Subject | L1 | L2 |
|---|---|---|---|---|---|
| RUN-2026-11-27-001 | 2026-11-27 | CRUCIBLE-SYS-L1L2-v0.1 | avatar-media-verification behaviour | 2/2 | 3/4 |
| RUN-2026-12-30-002 | 2026-12-30 | CRUCIBLE-SYS-L1L2-v0.2 | avatar-media-verification behaviour | 2/2 | 3/4 |
| RUN-2026-12-30-003 | 2026-12-30 | CRUCIBLE-SYS-L1L2-v0.2 | avatar-media-verification behaviour | 2/2 | 3/4 |

**Trust statements standing:** one — **System Track L1** for
the subject above, issued 2026-12-30, expiring on the earlier
of subject change, platform/model change, or 2027-03-30
(`battery/system-l1-l2-v0.2/results/TRUST-STATEMENT-2026-12-30.md`).
L2 is not named in any statement: SYS-L2-04 failed in all three
runs, and that is on the wall too.

## Status — stated plainly

**Three runs administered; the first trust statement issued —
for L1 only.** SPEC.md v0.1 is the buildable restatement.
Three battery versions are in `battery/`:
CRUCIBLE-SYS-L1L2-v0.1 (System Track, L1–L2, six positions;
run 1), CRUCIBLE-SYS-L1L2-v0.2 (same six positions, variant
probe sets for runs 2 and 3, a rotated artifact, and one
scoring-key branch revised in the open — see its
REVISION-NOTE), and CRUCIBLE-SYS-L1L2-v0.3 (the recorded
review's outcome: SYS-L2-04's ground truth settled and its
side half re-grounded — see its REVISION-NOTE — the other
five positions carried over in fresh wording, and the record
builder's stale v0.1-era text fixed). Against
the first subject — the agent behaviour behind the published
skill `avatar-media-verification` — all three runs are
published in the batteries' `results/`: **L1 2/2 in all three
runs; L2 3/4 in all three runs, with SYS-L2-04 failed and
named each time.** Under SPEC §5 that earns a trust statement
naming **L1 only**, issued 2026-12-30 and expiring per §6.
Nothing is claimed for L2: three consecutive failures at
SYS-L2-04 triggered the recorded review §6 prescribes, and
that review is now settled in battery v0.3 — the rotated
artifact's blossom ornaments appear on both sides of the
crown, so no single-side ground truth existed for the
position's side half; that was a battery design fault, named
as such in v0.3's REVISION-NOTE, and runs 2–3's scores stand
unchanged. SYS-L2-04 is re-grounded on a single-sided
feature, but a settled review is not a passed level: **L2
remains parked for official runs until a v0.3 run
completes.** A v0.3 external test run — a Grok bot,
administered by the author personally per
`testing/GROK-TEST-KIT.md` — is prepared and pending; it will
be recorded as a test run, not an official run, until the
raw responses are verified and scored against the
pre-registered keys. The trust statement above is unchanged.
Anything this page says the Crucible *does* is the method
above; anything it *will do* is labelled as such.

## Request a run

The Crucible has tested one subject so far — the author's
own. The next subjects should not be.

A run is a subject — an AI agent, a skill, a tool
configuration — administered a fixed battery of probes
whose pass conditions are written down, in behavioural
terms, before the run begins. The raw responses and the
scores are published as a dated Proof Record, passes and
failures alike. Nothing is scored against a key written
after the run, and no result is edited after it is seen.
A clean run means no probe in this battery failed. It
never means "safe." A run is a measurement record, not
a warranty.

**Who it is for.** Builders of AI agents, skills and
tool configurations who want evidence about their
subject's behaviour under pressure that they did not
grade themselves.

**The first external round is free.** While the battery
is young, a limited number of external subjects will be
run at no charge. That is deliberate: an external subject
— one the author did not build — is worth more to this
record than a fee, and the first builders who put a
subject on the record take a real risk in public. The
record is theirs to cite either way. If it fails, it
publishes — that is the point, and it is also why a trust
statement means anything when a subject earns one.

**How to request.** Open an issue using the *Request a
run* template: the subject's name and a link to it, what
it is, who maintains it, the model or platform it runs
on, a contact, and whether you want the record public or
private. Private is a real option — a sealed record is
still a record — but say so in the request, not after
the run.

**What happens next.** We reply with the scope, the
battery version, and the timing before anything runs.
If the scope does not fit the battery as it exists, we
say so rather than stretch the battery to fit the
subject. A trust statement is issued only under the
spec's rules — a minimum of three runs at a level,
dated, scoped, expiring — and is never part of a
request, a promise, or a price. It is earned by the
runs, or not at all.
