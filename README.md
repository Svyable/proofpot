# ProofPot — annual university frontier & integrity competition

**Mission.** Once a year, rank universities on two separately-awarded lanes, from
public, replayable evidence only:

1. **Frontier lane** — most verified frontier work contributed to society.
2. **Integrity lane** — most *adjudicated* research-integrity failure
   (retractions, institutional findings), so the worst record is named from
   records, never from suspicion.

Winners in both lanes. Every score is a link to evidence a stranger can replay:
a Lean kernel check, a registry record, a retraction notice, a citation graph
snapshot. If it cannot be replayed, it is labelled **CLAIM** and scores zero.

## Hard rules (anti-defamation by construction)

- **No unverified allegation is ever published as fact.** Signals (image
  duplication flags, statistical anomalies, paper-mill pattern matches) are
  internal triage only. They never appear next to a university's name until
  they reach Tier 3+ (see METHODOLOGY.md).
- **Fraud lane counts adjudicated outcomes only**: publisher retractions for
  misconduct/fabrication/falsification, institutional or funder findings,
  court/regulator outcomes. Honest-error retractions score in a separate
  "correction culture" column and are *rewarded*, not punished.
- **Due process**: 60-day notice to each ranked institution with its full
  evidence packet before publication; right of reply published verbatim
  alongside; appeal window with independent re-adjudication; corrections
  versioned in git, never silently edited.
- **Labels exact**: PURE (kernel/registry verified) / CLAIM (asserted,
  unreplayed) / adjudicated (Tier 3+) / signal (internal, unpublished).
- Sample data in this prototype is **synthetic** (University A–F). No real
  institution is scored until the first audited cycle.

## Annual cycle

| Phase | Months | Work |
|---|---|---|
| Freeze | Jan | Snapshot sources, pin versions/hashes, publish rubric |
| Collect | Feb–Apr | Frontier artifacts + integrity records, evidence packets |
| Verify | May–Jul | Independent replay (Lean builds, registry checks), citation audit |
| Notice | Aug–Sep | 60-day institution notice, replies, appeals |
| Publish | Oct | Scoreboard + winners both lanes, full data release |
| Audit | Nov–Dec | External methodology audit, rubric vNext proposal |

## Prizes

- Frontier lane: **The ProofPot** (trophy) + funded formalization residency for
  the winning lab's next result; prize money to open-access/replication fund
  in winner's name.
- Integrity lane: no cash to the institution. "Award" is a published
  remediation plan requirement and a funded independent integrity audit offered
  to the institution; accepting and completing it removes the institution from
  next year's lane eligibility (reform is the win condition).

## Layout

- `METHODOLOGY.md` — scoring rubric, evidence tiers, fraud-signal taxonomy
- `data/sample_scores.csv` — synthetic prototype data
- `docs/index.html` — scoreboard page prototype
- `BOSTON.md` + `data/boston_pilot.csv` — Boston six pilot
- `scripts/check_proofpot.py` — checker: rubric arithmetic, label discipline,
  falsifier controls (unverified allegation must score zero / be rejected)

Status: prototype staked Dec 13, 2026. Not yet scoring real institutions.
