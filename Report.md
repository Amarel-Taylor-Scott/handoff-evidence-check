# Handoff evidence check, revision 2

Private package review on 27 December 2026 UTC. This is a standalone instruction file. It works with text already in the conversation. It needs no setup, external service or code.

**Use revision 2 in the parent folder as Handoff.zip.** The first reader correctly identified an unconfirmed texture size but called a draft “earlier” without support. Revision 2 requires a source for chronology, including adjectives, and distinguishes when a document was written from when a change took effect.

## Preserved comparison

| Revision | Synthetic cases | Structured input orders | Package size |
| --- | --- | --- | --- |
| 1 | 11 | 318 | 1,943 bytes |
| 2 | 12 | 320 | 2,190 bytes |

Revision 2 reuses the original 11 prompts and adds one question about an undated paint proposal. It also removes the unused date attached to the structured texture proposal, consistent with the undated note the reader originally saw. The original archive, skill, test inputs, answers, reports and scripts remain unchanged in `history/v1`. Their hashes passed verification, and the original scripts still reproduce the saved results. Keep that copy for comparison.

## Package inspection

The ZIP contains one regular file named SKILL.md at the root. The text decodes as UTF-8. The name and description appear in the opening frontmatter. The extracted bytes match the local source. The archive passes its integrity check. The ZIP digest is recorded in smoke.json.

The packaging review used the Agensi documentation on allowed formats and packaging. No submission, platform validation, availability check for the name, installation or external action occurred.

## Local test with synthetic notes

The offline script read the handling table from the skill and applied it to preclassified notes. It retained the expected source labels in 320 of 320 orderings across 12 scenarios. Permutations exercise sensitivity to ordering. They represent the same 12 cases. The script supplies the interpretation of the notes, the date logic and the matching rules. These results alone cannot establish that a language model will follow the instructions.

| Synthetic scenario | Observed evidence in the local test |
| --- | --- |
| Mobile game texture | T until June 7 and U from June 8. The desktop choice and draft had no effect. Removing T before the change left a gap. |
| Benchmark | A and B used different versions. Only A supported version 1 until C was supplied. The matched increase was 88% minus 86%, or 2 percentage points. |
| Door finish | The inspection supported matte. The work order supported satin for the requested specification. Two conflicting inspections both remained visible. |
| Startup pilot | The confirmed focus was onboarding. A draft proposed reporting. A withdrawal left no confirmed choice. |
| Entry panel | Both note orders retained the effective eggshell specification. The separate reader exercise checks whether the draft date stays unknown. |

To repeat the structured test locally, run `python3 -B smoke.py` in this directory and compare the output with `smoke.json`. The Python scripts and test records are outside the ZIP.

A separate masked reading and its limitations are recorded in Reader.md. Its 12 cases are the same synthetic cases used here. The reversed-order repeat adds no new case.
