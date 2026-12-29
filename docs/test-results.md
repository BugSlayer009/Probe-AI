# Test and run record

## Latest local checks

- Unit suite: **66 passed**, **0 failed** with Python 3.15.0a7 on Windows 11.
- Harness: all **six starter-kit candidates** in **copilot and ai_only** mode after follow-up and relevance changes: **12/12 exit 0**, no validator problems, no warnings.
- Ranking: all six reports built against the same ranking job description; harness exit 0 and every candidate appeared once. After must-have prioritization, all six placeholder reports remain Inconclusive and show 0/4 must-have items assessed with evidence. This confirms formatting and deterministic order, not hiring accuracy.
- Reproducibility: all six starter-kit candidates in both modes were rerun twice; **12/12** repro checks produced identical brief, suggestions, feedback, notes and report.
- Root class entry: `entry.py:Copilot` candidate-01 run passed the harness.
- JSON-lines: an empty report-ranking request produced one JSON reply line and exited cleanly at EOF.
- Ranking unit test: shuffled input yields the same order; Inconclusive ranks above Not Author.

The harness says it checks format, evidence references, and time limits. A clean result is not a correctness score.

## Local latency sample

One isolated class-mode candidate-01 run reported:

| Method | Mean seconds | Maximum seconds |
| --- | ---: | ---: |
| start | 13.866 | 13.866 |
| suggest (3 calls) | 0.000105 | 0.000109 |
| asked (3 calls) | 0.000095 | 0.000112 |
| record (3 calls) | 0.1422 | 0.1510 |
| notes (3 calls) | 0.000170 | 0.000264 |
| report | 0.540 | 0.540 |

This run had no harness time-limit violations. The harness limit is 600 seconds for start and 20 seconds for the other methods. A separate sampled parent-process working set peaked at 23.35 MB; it does not include a complete process-tree peak. The environment reported Windows 11, Python 3.15.0a7, and 8 logical CPUs. This is not the organizer's Linux/T4 environment.

No local language model is loaded, so VRAM use is 0 MB. Docker was not available, so no Docker image, offline container, or T4 measurement is claimed.

## Additional checks added this pass

- Fixed-seed fuzz: **300** bounded Unicode/control-character answer inputs ran through `asked`, `record`, notes and report serialization without exceptions or invalid JSON.
- Malformed ranking records are ignored deterministically; a regression test reproduces the prior crash and confirms shuffled rows yield the same output. All six build-guide `cite_*` operation names are exercised against real resume, JD, build, answer, code, and main-branch commit sources.
- Candidate ranking gives evidence-backed must-have coverage tie priority among equal verdicts and then uses disclosed weighted points; a regression test verifies must-have evidence beats a higher nice-to-have level.
- Project relevance uses repository-line overlap and attaches source citations; it is explicitly described as a question-planning cue and does not claim skills from keywords.
- Answer facts are now matched against tracked implementation files, excluding README/Markdown-only text; a regression test confirms that README prose alone cannot ground an answer.
- Metamorphic source-matching checks cover case/order/filler changes and a small spelling error. They do not establish semantic accuracy or multilingual equivalence.

## Not covered

- No browser end-to-end test runner is configured; automated frontend control coverage is 0.
- No 14-persona synthetic dataset or truth-label accuracy result exists.
- No broad malformed-input fuzzing, non-English injection suite, or full fairness metamorphic suite exists.
- The local suite does not prove that every function branch is complete.
