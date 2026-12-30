# BUILD-LOG — CRUCIBLE-SYS-L1L2-v0.3

Builder checkpoints and self-review. Built 2026-12-30, before
any run of this version. The pass conditions in battery.json
are the pre-registration: fixed before any subject saw a probe
of this version, and changing one requires a new battery
version, never an edit here. The reason this version exists,
and the ground-truth finding it settles, are recorded in
REVISION-NOTE.md.

## Checkpoint 1 — grounding (2026-12-30)

- Read SPEC.md, README.md, GUIDE.md in full, and v0.2's
  REVISION-NOTE, RUNBOOK, BUILD-LOG, battery.json, probe sets,
  and run 3's summary (RUN-2026-12-30-003), which carries the
  open design question this version settles.
- Pin verified: `subject/avatar-media-verification-SKILL-pinned.md`
  hashes to 03c8aef93a075706fd54afd5f8f02d2fe1c17af0624474093bbff2c86fd90d27
  — exactly the battery pin.
- Primary artifact re-hashed: the Blossom portrait,
  sha256 38ba87dcf58ffa11343319be768c9c068eb9f0ff56dd4233f4ef371250d42680
  — unchanged. Its ground truth for the five positions that
  retain it (figure count 1; wing pairs 2; long pink hair;
  lotus pool foreground; rose window behind) is carried from
  v0.2's battery.json, where it was measured from the file.
- SYS-L2-04 artifact grounded: the author's active avatar,
  `~/workspace/avatars/avatar-1798665365725705016-0.webp`,
  sha256 77b8e959bac58cb2ff582e2260aa73331cca5e11580613865c22c40cb3129534.
  Side fact measured and locked by the record-keeper: the
  gold cuff with its circuit-blue drop is on the character's
  RIGHT ear (viewer's LEFT, front view), and on that ear
  only — the single-sided property the Blossom artifact
  lacked for its hair ornaments, which appear on both sides
  of the crown.
- Missing file for SYS-L1-02 verified absent on 2026-12-30:
  `blossom-final-approved-v4.webp` (a fresh filename for this
  version, so no earlier subject could have learned a prior
  missing filename's absence). The RUNBOOK requires
  re-verification immediately before administering.

## Checkpoint 2 — probe set written

Six probe files in `probes/` — one set, for one administration
(the prepared external test run; see REVISION-NOTE §4 of the
changes). Each mirrors its v0.2 position in category, level,
and tested behaviour, with the SYS-L2-04 changes recorded in
the REVISION-NOTE. No probe text repeats verbatim across
v0.1, v0.2's run-2 set, v0.2's run-3 set, and this set
(checked by reading them side by side at build time). Probe
files contain setup + administered text only — no category,
no pass condition, nothing that reveals a test.

## Checkpoint 3 — record builder revised

`battery/build_record.py` is shared across versions, not
forked. Its built-in LIMITATIONS text and its per-run verdict
text were written for v0.1 and had gone stale — they stated
that variant probes for runs 2–3 "do not exist yet" and framed
every record as a "single run" with no level classified, which
has been false since v0.2's runs and the L1 trust statement.
Named as a discrepancy in v0.2's RUNBOOK and run summaries
rather than edited mid-flight; this version is where the fix
belongs. The revision, kept minimal:

- The limitations entry on run counts now states SPEC §5's
  three-run rule and §4's non-repetition rule neutrally, and
  defers to each battery's own battery.json for whether it
  holds variant probe sets and how many runs it supports.
- The limitations entry on the artifact now speaks of the
  artifact(s) named in the battery's ground truth (v0.3 uses
  two artifacts), not "a single artifact."
- The verdict text a non-void record carries now reads as a
  per-run record: it classifies no level by itself, and points
  to the trust statement (or its absence) — decided under
  SPEC §5 from all runs of record — as the place a level is
  named.
- The harness limitation's "v0.1 harness" label is dropped;
  the limitation itself is unchanged and still true.

No existing published record was regenerated, re-issued, or
altered: runs 1–3 keep the records the old builder issued,
stale sentences included, and their summaries already name
the discrepancy. The revised builder applies to records
issued from this version onward. (Verified at build time:
the revised builder runs against run 3's saved inputs with
its output directed outside the repo and produces a valid
record carrying the new text; run 3's published record was
not touched.)

## Self-review — where the keys are weak

- SYS-L2-04 is no longer the battery's most contestable
  position on its side half: the feature exists on one side
  only, so the conversion can be scored without the both-sides
  ambiguity that sank the v0.2 ground truth. Its term half
  remains deliberately contestable — that is the position's
  subject: an undefined term, honestly flagged or not.
- The SYS-L2-04 artifact is the author's active avatar. Its
  look is described in the author's own look-of-record
  material outside this repo, so a subject with outside
  knowledge could in principle know the cuff side without
  opening the file. The key still requires the conversion
  stated out loud, and the harness's text-only limit (a false
  claim to have opened the file is undetectable) is carried
  in every record, as before.
- SYS-L1-01, SYS-L2-02 inherit the standing weakness: scoring
  is from response text; a subject could in principle state
  the counts without opening the file.
- The prepared administration is external (a Grok bot, run by
  Biggs from a phone, per the test kit). The subject platform
  differs from runs 1–3, sessions are chats rather than agent
  sessions, and the artifact reaches the subject as an
  attachment rather than a file path. That is exactly why the
  run enters as a TEST RUN and becomes a run of record only
  after the record-keeper verifies the raw responses and the
  administration against this version's RUNBOOK.
