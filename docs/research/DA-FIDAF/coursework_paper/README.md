# DA-FIDAF coursework manuscript

The v0.5 coursework paper evaluates closed-loop federated intrusion detection on ToN-IoT. It reports matched-seed comparisons for overlapping windows W1 and W3, uses simulated clients, and describes the limits of the non-DP evaluation. The GAP-5 ICDCS draft covers a separate study. See the [GAP-5 manuscript archive](../GAP-5/paper_drafting/README.md).

## Current draft

| Artifact | Link |
| --- | --- |
| Manuscript | [v0.5 PDF](ieee_6page_v0_5/DA_FIDAF_COURSEWORK_IEEE_v0_5.pdf) |
| Source | [LaTeX](ieee_6page_v0_5/main.tex) · [Bibliography](ieee_6page_v0_5/references.bib) |
| Evidence | [Claim-to-evidence matrix](ieee_6page_v0_5/CLAIM_EVIDENCE_MATRIX.md) · [v0.4 statistical verification](ieee_6page_v0_4/STATISTICAL_VERIFICATION.md) |
| Readiness | [Reference verification](ieee_6page_v0_5/REFERENCE_VERIFICATION.md) · [Internal review](ieee_6page_v0_5/FINAL_PEER_REVIEW.md) · [Submission readiness](ieee_6page_v0_5/SUBMISSION_READINESS.md) |

Authorship and consent, final reference verification, AI disclosure, venue requirements, and institutional review of restricted artifacts remain open. The public v0.4, v0.4.1, and v0.5 sources and PDFs use anonymous author blocks while those decisions are pending. The review records describe their original draft versions.

## Version history

| Version | PDF | Review record |
| --- | --- | --- |
| v0.4.1 | [PDF](ieee_6page_v0_4_1/DA_FIDAF_COURSEWORK_IEEE_v0_4_1.pdf) | [Scientific review](ieee_6page_v0_4_1/FINAL_SCIENTIFIC_REVIEW.md) |
| v0.4 | [PDF](ieee_6page_v0_4/DA_FIDAF_COURSEWORK_IEEE_v0_4.pdf) | [Revision changelog](ieee_6page_v0_4/REVISION_CHANGELOG.md) |
| v0.3 | [PDF](ieee_6page_v0_3/DA_FIDAF_COURSEWORK_IEEE_v0_3.pdf) | [Revision changelog](ieee_6page_v0_3/REVISION_CHANGELOG.md) |
| v0.2 | [PDF](ieee_6page_v0_2/DA_FIDAF_COURSEWORK_IEEE_v0_2.pdf) | [Revision changelog](ieee_6page_v0_2/REVISION_CHANGELOG.md) |
| v0.1 | [PDF](ieee_6page_v0_1/DA_FIDAF_COURSEWORK_IEEE_v0_1.pdf) | [Submission readiness](ieee_6page_v0_1/SUBMISSION_READINESS.md) |

## Build the current draft

From `ieee_6page_v0_5/`, use a TeX installation with IEEEtran and BibTeX.

```sh
pdflatex -halt-on-error -jobname=DA_FIDAF_COURSEWORK_IEEE_v0_5 main.tex
bibtex DA_FIDAF_COURSEWORK_IEEE_v0_5
pdflatex -halt-on-error -jobname=DA_FIDAF_COURSEWORK_IEEE_v0_5 main.tex
pdflatex -halt-on-error -jobname=DA_FIDAF_COURSEWORK_IEEE_v0_5 main.tex
```

The build uses the checked-in aggregate figures. The optional Python plotting scripts require authorized access to the GAP-3 evidence directory. Set `DAFIDAF_GAP3_EVIDENCE_DIR` to that directory before regenerating figures. Raw datasets, run-level outputs, and the experimental runner remain under controlled access.
