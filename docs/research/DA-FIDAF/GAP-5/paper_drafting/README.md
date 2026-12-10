# GAP-5 manuscript archive

The ICDCS 2027 manuscript is a working draft. Start with the v0.5 paper and its readiness audit, then use the earlier versions and review records to trace revisions.

| Stage | Manuscript and evidence |
| --- | --- |
| v0.5 working draft | [PDF](phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf) · [Markdown](phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.md) · [LaTeX](phase13_manuscript_v0_5/main.tex) · [Changelog](phase13_manuscript_v0_5/GAP_5_V0_5_CHANGELOG.md) · [QA report](phase13_manuscript_v0_5/GAP_5_V0_5_QA_REPORT.md) |
| v0.5 readiness and review | [Readiness audit](phase13_manuscript_v0_5/GAP_5_V0_5_FINAL_SUBMISSION_READINESS_AUDIT.md) · [Independent review](phase14_independent_final_audit/GAP_5_V0_5_INDEPENDENT_REVIEWER_REPORT.md) · [Scientific consistency matrix](phase14_independent_final_audit/GAP_5_V0_5_SCIENTIFIC_CONSISTENCY_MATRIX.md) · [Submission checklist](phase14_independent_final_audit/GAP_5_V0_5_SUBMISSION_READINESS_CHECKLIST.md) · [Author confirmation checklist](phase13_manuscript_v0_5/GAP_5_V0_5_AUTHOR_CONFIRMATION_CHECKLIST.md) |
| v0.4 draft and revision review | [PDF](phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf) · [Markdown](phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.md) · [Correction matrix](phase12_independent_review/GAP_5_V0_4_CORRECTION_MATRIX.md) · [Readiness assessment](phase12_independent_review/GAP_5_V0_4_FINAL_READINESS_ASSESSMENT.md) |
| v0.3 and Phase 9 audit | [Manuscript](GAP_5_MANUSCRIPT_DRAFT_v0_3.md) · [Audit QA report](phase9_independent_audit/GAP_5_PHASE9_QA_REPORT.md) · [Statistical validity](phase9_independent_audit/GAP_5_STATISTICAL_VALIDITY_AUDIT.md) · [Reproducibility](phase9_independent_audit/GAP_5_REPRODUCIBILITY_AUDIT.md) |
| Citation verification | [Citation evidence matrix v0.2](GAP_5_CITATION_EVIDENCE_MATRIX_v0_2.md) · [Phase 15 content-level verification](phase15_reference_verification/GAP_5_PHASE15_CONTENT_LEVEL_SEARCH_REPORT.md) |

The [study index](../README.md) links to the frozen protocol and aggregate results. The [publication manifest](GAP_5_PUBLICATION_MANIFEST_v0_1.md) records the original Phases 4–8 archive.

To rebuild v0.4 or v0.5, run `pdflatex main.tex`, `bibtex main`, and two further `pdflatex main.tex` passes from the corresponding manuscript directory. The v0.4 source uses the Phase 6 figure PDFs. The v0.5 source uses the aggregate figure PDFs under its own `figures/` directory.

Author sign-off, citation checks, and restricted artifact availability are tracked in the readiness documents. Raw datasets, run-level outputs, and restricted implementation components remain under controlled access.
