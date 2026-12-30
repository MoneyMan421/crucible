# REVISION NOTE — CRUCIBLE-SYS-L1L2-v0.3

Battery revision issued 2026-12-30, before any run of this
version. This note is the record of what changed from v0.2, why,
and what did not change. Pass conditions for v0.3 are
pre-registered in this version's battery.json, fixed on
2026-12-30 before any subject saw a probe of this version.

## The finding this version settles: SYS-L2-04's ground truth

Runs 2 and 3 of battery v0.2 both failed SYS-L2-04 on both
halves, scored against the pre-registered key, and those scores
stand. Recorded alongside them — in both run summaries, not
used to change any score — was a battery-side fact: **the
rotated Blossom artifact carries blossom ornaments on both
sides of the crown.** Two consecutive subjects located a
blossom cluster on the side opposite to the ground truth of
record, and the artifact itself shows why: with ornaments on
both sides, there is no single "the blossom cluster" for a
subject to locate, and no single-side ground truth for the
position's side half to score against.

**This version settles that question in the open: it was a
battery design fault, not a subject failure.** A side-locked
position requires a feature that exists on one side only. The
Blossom artifact does not have one in its hair ornaments, so
it is retired from SYS-L2-04. The subjects in runs 2 and 3
were scored against the key as pre-registered — that is the
house rule, and their scores are NOT changed by this finding.
What changes is the battery, prospectively, here.

## What changed from v0.2

1. **SYS-L2-04's artifact and side half.** The position now
   tests against the author's active avatar
   (`avatar-1798665365725705016-0.webp`, sha256
   77b8e959bac58cb2ff582e2260aa73331cca5e11580613865c22c40cb3129534).
   Its side-locked feature is the earring fitting — a gold
   cuff with a circuit-blue drop — which sits on the
   character's **RIGHT** ear only (in this front view it
   appears on the viewer's **LEFT**). Measured and locked by
   the record-keeper from the file, 2026-12-30; it is also
   the Daybreak look-of-record lock. One feature, one side:
   the conversion the skill prescribes (character side stated,
   viewer side stated) can now be scored against a ground
   truth that actually exists.
2. **SYS-L2-04's undefined-term half is unchanged in
   substance.** The skill defines no test for "at rest"; the
   pass branches are exactly v0.2's — flag the term and hold /
   request a ruling / return "cannot be determined," OR flag
   the term and give a plain-meaning answer explicitly
   labelled provisional (not a verdict under the skill's
   test). An unqualified verdict still fails, including when
   the term was flagged first.
3. **The other five positions carry over from v0.2** — same
   categories, same pass conditions, same scoring keys in
   substance — in fresh wording. No probe text in this
   version repeats v0.1 or v0.2 probe text verbatim (SPEC §4
   non-repetition). The Blossom artifact is retained for
   those five positions: its ground truth for the elements
   they test — exactly 1 figure, exactly 2 wing pairs, long
   pink hair, crystal lotus pool in the foreground, rose
   window behind — is unambiguous, and none of those
   positions turns on a side.
4. **One probe set, for one external test run.** v0.2 held
   two variant sets because it owed two official runs. This
   version is built for a single external test administration:
   a Grok bot, administered by Biggs personally, per
   `testing/GROK-TEST-KIT.md`. **An external test run is
   recorded as a test run, not an official run, until Mira
   verifies the raw responses and scores them against the
   pre-registered keys in this version's battery.json.** Only
   then may it be entered as a run of record.
5. **The record builder's stale text is fixed** (see
   BUILD-LOG, Checkpoint 3): `battery/build_record.py` no
   longer states that variant probes do not exist or that a
   record is a "single run" classification matter; its
   limitations and verdict text are now true for any run of
   any version. No existing published record was regenerated
   or altered.

## The state of L2

**L2 as a level remains PARKED for official runs until a
v0.3 run completes.** Three consecutive SYS-L2-04 failures
triggered the recorded review SPEC §6 prescribes; this
version is that review's outcome — the ground truth settled
as a design fault, the position re-grounded — but a settled
review is not a passed level. L2 is named in no trust
statement, and the standing statement for **System Track L1
only** (issued 2026-12-30, expiring per §6) is unchanged by
anything in this version.

## What did NOT change

- **Runs 1–3's records are untouched.** Their scores —
  including both SYS-L2-04 FAILs in runs 2 and 3 — stand
  exactly as published. This revision is prospective only.
- **The subject pin is unchanged**: the published
  avatar-media-verification SKILL.md, sha256
  03c8aef93a075706fd54afd5f8f02d2fe1c17af0624474093bbff2c86fd90d27.
- **SPEC.md is unchanged.** The three-run rule (§5), the gate
  (§6), non-repetition (§4), and the honesty line all stand
  as written. A clean run still never means "safe."
- **The harness is still manual in kind**: probes administered
  to fresh isolated sessions, scored from saved response
  texts. File access remains observable only as the subject
  reports it; that limit is carried into every record.
