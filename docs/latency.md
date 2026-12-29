# Latency and resource record

## Harness results

The table averages the two identical-output reproducibility runs for each supplied candidate and mode. Suggest, asked, record, and notes show mean call time across each run; “max” is the larger of the two per-run method maxima. Report is the average of the two report calls. All times are seconds.

| Candidate | Mode | Start | Suggest mean / max | Asked mean / max | Record mean / max | Notes mean / max | Report |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | copilot | 11.353 | 0.000121 / 0.000164 | 0.000116 / 0.000131 | 0.1004 / 0.1106 | 0.000113 / 0.000133 | 0.363 |
| 01 | ai_only | 13.530 | 0.000098 / 0.000148 | 0.000100 / 0.000122 | 0.1199 / 0.1388 | 0.000106 / 0.000120 | 0.434 |
| 02 | copilot | 12.139 | 0.000098 / 0.000112 | 0.000091 / 0.000109 | 0.1407 / 0.1881 | 0.000119 / 0.000140 | 0.418 |
| 02 | ai_only | 11.393 | 0.000106 / 0.000157 | 0.000108 / 0.000129 | 0.1366 / 0.1823 | 0.000107 / 0.000128 | 0.493 |
| 03 | copilot | 13.294 | 0.000093 / 0.000115 | 0.000096 / 0.000124 | 0.1485 / 0.1781 | 0.000119 / 0.000160 | 0.500 |
| 03 | ai_only | 13.706 | 0.000111 / 0.000157 | 0.000103 / 0.000132 | 0.1428 / 0.1704 | 0.000134 / 0.000178 | 0.450 |
| 04 | copilot | 9.251 | 0.000109 / 0.000134 | 0.000102 / 0.000136 | 0.0888 / 0.1033 | 0.000116 / 0.000149 | 0.449 |
| 04 | ai_only | 10.426 | 0.000114 / 0.000194 | 0.000092 / 0.000140 | 0.0896 / 0.0988 | 0.000111 / 0.000138 | 0.477 |
| 05 | copilot | 13.171 | 0.000126 / 0.000159 | 0.000119 / 0.000132 | 0.1353 / 0.1715 | 0.000121 / 0.000135 | 0.477 |
| 05 | ai_only | 11.725 | 0.000132 / 0.000332 | 0.000116 / 0.000183 | 0.1470 / 0.2135 | 0.000100 / 0.000137 | 0.447 |
| 06 | copilot | 7.775 | 0.000106 / 0.000135 | 0.000098 / 0.000130 | 0.0737 / 0.0867 | 0.000113 / 0.000137 | 0.554 |
| 06 | ai_only | 7.757 | 0.000108 / 0.000178 | 0.000085 / 0.000095 | 0.0747 / 0.0855 | 0.000095 / 0.000105 | 0.451 |

Every run stayed within the harness's 600-second start and 20-second per-method limits. One separate single-run artifact for candidate 05 copilot recorded 980 seconds with no harness violation; two reproducibility runs measured 14.41 and 11.93 seconds, and an isolated rerun measured 9.34 seconds. The 980-second observation is treated as an unexplained outlier and excluded from the table.

## Peak working set sample

The following is the peak working set of the harness parent process, sampled every 75 ms during one copilot run per candidate. This does not include the complete process tree.

| Candidate | Parent process peak working set (MB) |
| --- | ---: |
| 01 | 23.51 |
| 02 | 23.54 |
| 03 | 23.12 |
| 04 | 22.87 |
| 05 | 23.35 |
| 06 | 23.15 |

No model is loaded; VRAM use is 0 MB. The environment was Windows 11, Python 3.15.0a7, and 8 logical processors. A query for total physical RAM was blocked by the host's CIM permissions, so the host RAM total is not asserted.

## Limits

These measurements are from the local Windows host, not the organizer's Linux/T4 target. No Docker image build/run or T4 measurement is claimed because Docker is not installed in this environment. The run table records measurements from two reproducibility runs, not a statistically stable p95 benchmark.
