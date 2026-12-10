# Phase 13/14 — GAP-5 v0.5 Submission Readiness Checklist (IEEE ICDCS 2027)

- **Final Verdict:** **B. READY AFTER AUTHOR CONFIRMATIONS**
- **Target Deadlines (Verified Official CFP):** Abstract Registration **January 6, 2027**; Full Paper Submission **January 13, 2027 (AoE)**; Track 5 (*Interplay of AI and Distributed Systems*).

---

## Prioritized Action & Sign-Off Checklist

| Priority | Item | Status | Owner | Exact Action Required Before HotCRP Upload |
|---|---|---|---|---|
| **P0** | **AI Disclosure Model Version Confirmation** | **AUTHOR CONFIRMATION REQUIRED** | Author | Confirm whether exact model version strings for **ChatGPT (OpenAI)**, **Codex (OpenAI)**, and **Gemini Neon (Google)** exist in personal logs; if so, insert them in `main.tex` §Use of AI Disclosure, otherwise formally ratify the current transparent non-availability disclosure. |
| **P1** | **Full-Text Read of `5` Non-Local References** | **AUTHOR CONFIRMATION REQUIRED** | Author | Personally verify full texts of `yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut` (`arXiv:2004.07780`), `arp2022dos` (USENIX Security 22 PDF), and `engelen2021troubleshooting` (IEEE SPW 2021) to confirm all §I/§II/§VI claims. |
| **P1** | **External Runner & Run-Level IP Status** | **BLOCKED (Institutional/IP)** | Author / Institution | Confirm that §VII's four-tier availability wording accurately reflects institutional/IP status on submission day (no action needed if runners remain restricted). |
| **P2** | **Algorithm 1 Float Numbering (`main.tex`)** | **PARTIALLY VERIFIED** | Optional Pre-Upload Edit | Move Algorithm 1 out of `\begin{figure}` into a dedicated `algorithm` / ruled float so LaTeX figure numbering (`Fig. 1–5`) matches `GAP_5_MANUSCRIPT_v0_5_ICDCS.md` 1-to-1 and §III-B cites `Algorithm 1` rather than `Fig. 2`. |
| **P3** | **`SD`/`EMA` First-Use Ordering & `6.38pt` Line Break** | **PARTIALLY VERIFIED** | Optional Pre-Upload Edit | Add `SD` expansion to Table II footnote, expand `EMA` before bold heading in §III-D, and optionally rewrap lines 167–176 to remove the final `6.38pt` overfull `\hbox`. |
| **PASS** | **Empirical, Statistical, Figure, BibTeX & Double-Blind Integrity** | **VERIFIED (`PASS`)** | Complete | `20/20` Holm parity, `8/8` Table III parity, `32/32` BibTeX citations, `5/5` anonymized clean-label vector PDFs, `8/11` pages, scrubbed PDF metadata. |
