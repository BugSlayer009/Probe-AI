# Probe AI — Research & Technical Note

## Problem

A resume describes work from the candidate's perspective. Repository history, code and test output can help an interviewer ask more specific questions, but none proves authorship on its own. Probe AI brings these sources into one local interview workspace and keeps the original evidence visible.

## Design choices

- **Source-linked review** — `Cite` checks references against the supplied material. A missing match remains unverified. This avoids treating incomplete evidence as a false claim.
- **Local analysis** — the core reads a local Git checkout and supplied text. Deterministic rules make a finding repeatable and inspectable. The trade-off is limited understanding of paraphrases and complex answers.
- **Human control** — the interviewer can choose questions, review answers and save notes. The report presents provisional signals for review. It cannot determine honesty or future performance.

## How it works

1. The web room accepts a resume, role description, local repository path and optional build output. Text-based PDFs can be imported as text.
2. `resume.py` and `jd.py` extract project and role context. `repofacts.py`, `claims.py` and `buildlog.py` inspect repository facts and supplied output.
3. `copilot.py` uses the findings to suggest focused questions. The interviewer records the question and candidate response.
4. The report combines cited findings and provisional answer signals. The web room can save a session in local SQLite or export a JSON report.

```mermaid
flowchart LR
  A[Resume and role] --> C[Parse context]
  B[Local Git and supplied logs] --> D[Collect evidence]
  C --> E[Interview plan]
  D --> E
  E --> F[Questions and answers]
  F --> G[Reviewable report]
  D --> G
```

## Validation and limits

The local review build passed 79 unit tests. The supplied starter kit passed 12 candidate/mode reproducibility checks, with 24 run validations reporting no problems or warnings. These checks cover implementation behavior and output consistency. They do not establish assessment accuracy or fairness. The answer signals remain heuristic and require interviewer judgment.

See [architecture](architecture.md), [build guide review](build-guide-review.md), and [requirement checklist](requirements-traceability.md) for implementation details and remaining work.
