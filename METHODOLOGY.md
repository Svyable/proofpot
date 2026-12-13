# ProofPot methodology v0.1 (prototype)

## Frontier lane scoring (per institution, per year, cap-normalized)

| Component | Weight | Evidence required (else 0) |
|---|---:|---|
| Verified formal results | 30 | Lean/other proof-assistant artifact, exact-head build exit 0, zero sorry, standard axioms, independent replay log |
| Registry-recorded results | 15 | Palomar / formal-conjectures / equivalent registry entry with statement match |
| Open-problem progress | 20 | Exact statement, prior-art audit, label novel/classical/conditional; conditional ≠ solved |
| Replication & openness | 15 | Data/code availability, independent reproductions, registered reports |
| Societal impact | 20 | Citations in policy/clinical/industrial standards, patents used, datasets reused — source-linked, field-normalized |

Normalization: per research-active FTE and per research spend bands reported
side-by-side with raw totals; no single blended rank hides the denominator.
Anti-gaming: salami/duplicate artifacts deduplicated by statement hash;
self-citation excluded; citation cartels flagged as signal only.

## Integrity lane scoring (adjudicated only)

| Component | Weight | Source |
|---|---:|---|
| Misconduct retractions (fabrication/falsification/plagiarism) | 40 | Retraction Watch reason codes + publisher notice |
| Institutional/funder misconduct findings | 30 | Published investigation reports |
| Paper-mill / bought-authorship adjudications | 15 | Publisher/institutional determinations |
| Repeat-offender concentration | 15 | Same lab/PI multiple adjudicated cases |

Honest-error retractions and corrections: separate positive column
("correction culture"), never subtracted. A university that retracts fast
and transparently should rise, not fall.

## Evidence tiers

- **Tier 0 — signal** (internal only, never published with a name):
  image-duplication flags, text-similarity, statistical anomalies
  (GRIM/SPRITE-style, p-curve), paper-mill pattern matches, citation anomalies.
- **Tier 1 — documented concern**: journal expression of concern, PubPeer
  thread with reproducible analysis. Published only as aggregate counts,
  no institution ranking contribution.
- **Tier 2 — formal process**: institutional investigation opened,
  funder inquiry. Aggregate counts only.
- **Tier 3 — adjudicated**: retraction for misconduct, institutional/funder
  finding, court outcome. **Only Tier 3+ scores in the integrity lane.**
- **Tier 4 — adjudicated + unremediated**: repeat/concealment; weight ×1.5.

## Fraud-signal taxonomy (triage, Tier 0)

Image duplication/manipulation · text recycling/plagiarism · data fabrication
indicators · statistical impossibility · paper-mill fingerprints (template
structure, tortured phrases, bought authorship) · citation manipulation ·
peer-review fraud · undisclosed conflicts. Each signal requires a named
reproducible test before it can even enter Tier 1 aggregate counts.

## Due process & appeals

60-day pre-publication notice with full packet → verbatim reply published →
30-day appeal → independent re-adjudication by reviewers with no scoring
role → versioned correction in git with changelog. Institutions may submit
remediation evidence at any time; completed remediation is published with
the same prominence as the original score.

## Data sources (pinned snapshots, hashed)

Retraction Watch database · Crossref/OpenAlex citation graph · Palomar
registry · Formal Conjectures · arXiv · publisher retraction notices ·
institutional investigation reports · ORCID/ROR institution identifiers.
Every input snapshot: date, version, SHA-256 in the release manifest.

## Known limitations

Coverage biases toward formal/quantitative fields in frontier lane and
biomedical in integrity lane; field-normalized bands mitigate, not eliminate.
Absence of adjudicated cases ≠ absence of misconduct — lane measures
*recorded* failure, stated on the scoreboard in those words.
