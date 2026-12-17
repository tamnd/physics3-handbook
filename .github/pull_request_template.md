Part of #N.

## Changes

- ...

## Checks

- `scripts/ci.sh`: roadmap checks pass, no em dash and no en dash
- `phb check`: 0 faults, 0 warnings
- `phb build M1`: PDF 31 pages, EPUB ok
- Go: `go test ./sims/M1/...` on server3, all pass
- Lean: `lake build` of physics3-lean on server3, 0 sorry, axioms: propext, Classical.choice, Quot.sound
- Host: server3, commit abc1234

## Measures

| Measure | Value | Budget |
| --- | --- | --- |
| Pages of the chapter | 31 | 32 |
| Problems | 18 (7, 7, 4) | 15 |
| Problems of each kind | estimation 3, derivation 4, computation 3, data 3, context-rich 5 | 1 of each |
| Figures | 14 | |
| Labs | 1 home lab, 1 data lab | 1 |
| Simulations | 1 | 1 |
| Formal statements tied | 6 of 6 | |
| Vietnamese text | all files, same structure | all files |

## Safety

The labs of this pull request and their safety boxes, or "No labs".

## Doubts

None. (Or links to the doubt issues.)
