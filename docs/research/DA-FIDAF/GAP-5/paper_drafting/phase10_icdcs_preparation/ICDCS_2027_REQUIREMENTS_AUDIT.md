# IEEE ICDCS 2027 — Official Requirements & Compliance Audit

- **Target Venue:** 47th IEEE International Conference on Distributed Computing Systems (IEEE ICDCS 2027)
- **Conference Dates & Location:** July 5–8, 2027 — Melbourne, Australia
- **Official Website:** `https://icdcs2027.icdcs.org/`
- **Audit Scope:** Compliance assessment of DA-FIDAF GAP-5 (`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`, `6,954` words) against the official IEEE ICDCS 2027 Call for Research Papers (CFP).

---

## 1. Official Submission Deadlines & Format Requirements

| Requirement | Official IEEE ICDCS 2027 Specification | Current `v0.3` Status | Action Required |
|---|---|---|---|
| **Abstract Registration** | January 6, 2027 (AoE) | Not yet registered | Register anonymized abstract (`<= 250` words) on HotCRP before deadline. |
| **Full Paper Submission** | January 13, 2027 (AoE) | Draft `v0.3` (Markdown, `6,954` words) | Convert to IEEE LaTeX (`v0.4`) and compress to `<= 11` pages total. |
| **Notification** | March 11, 2027 | N/A | N/A |
| **Page Limit** | **Maximum 11 pages TOTAL**, including main text, figures, tables, appendices, references, **and mandatory Use of AI Disclosure**. | `6,954` words + `7` tables + `5` figures + `32` references (~`13–15` IEEE 2-column pages if unedited). | **CRITICAL:** Trim ~`1,400–1,800` words and consolidate tables/figures to fit strictly within `11` pages without shrinking fonts or margins. |
| **Template & Typography** | Official IEEE Conference Template (US Letter, two-column, 10-pt type). Modifying margins, spacing, or font sizes causes desk rejection. | Markdown draft with inline backticks. | Port to unmodified `IEEEtran` (`\documentclass[conference]{IEEEtran}`), strip backticks, verify US Letter PDF. |
| **Submission System** | HotCRP (official ICDCS 2027 review site). | N/A | Verify PDF metadata stripping prior to HotCRP upload. |

---

## 2. Double-Blind Review Requirements

IEEE ICDCS 2027 enforces **strict double-blind reviewing**. Violations risk desk rejection:

1. **Remove Author & Institutional Identifiers:** Omit all author names, affiliations, grant numbers, and acknowledgments from the submission PDF.
2. **Third-Person Self-Citation:** Refer to prior DA-FIDAF stages (e.g., `ToN-IoT` baseline stages) in the third person, or cite them neutrally without claiming authorship, and do **not** expose internal stage identifiers (`GAP-1`–`GAP-5`) that trace directly to the public repository.
3. **Public Repository Anonymization (CRITICAL):** The public GitHub repository (`rose1996iv/da-fidaf`) is publicly indexed and contains commit history and author-linked metadata. **Do NOT include the GitHub URL in the double-blind submission PDF.** Either provide a strictly anonymized read-only snapshot (e.g., Anonymous GitHub / anonymized archival link containing zero account identifiers) or state that protocols and aggregate artifacts will be linked upon de-anonymization.
4. **PDF Metadata Scrubbing:** Ensure LaTeX compilation strips `\pdfinfo` author/creator fields and local file paths.

---

## 3. Mandatory Use of AI Disclosure & Prohibited Uses

ICDCS 2027 permits responsible use of AI/LLM tools for research support and scholarly writing **only** under strict disclosure rules:

- **Mandatory Section (Inside 11-Page Limit):** Include an explicit **Use of AI Disclosure** section (typically placed immediately before or after References, within the 11-page ceiling) detailing:
  1. Specific AI tools used,
  2. Purpose of use,
  3. Extent of contribution, and
  4. Human verification/validation performed.
- **Desk-Rejection Triggers:** Using AI to fabricate results, data, citations, code, or artifacts, or omitting disclosure of AI-assisted text, triggers **immediate desk rejection**.
- **Audit Readiness:** Full verified inventory is prepared in [`GAP_5_AI_DISCLOSURE_INVENTORY.md`](GAP_5_AI_DISCLOSURE_INVENTORY.md).

---

## 4. Scope-Related Desk-Rejection Guardrails

The ICDCS 2027 CFP explicitly warns that **pure AI/ML papers lacking a meaningful, substantive connection to distributed systems face desk rejection without review**.

- **Target Track 5 (*Interplay of AI and Distributed Systems*):** Explicitly lists *Federated and Decentralized Learning*, *AI for Network, Traffic, and Resource Management, Analysis, and Control*, and *AI for Distributed Systems Observability and Diagnosis*.
- **Secondary Track 4 (*Security and Privacy*):** Explicitly lists *Privacy-preserving distributed computing*, *ML security*, and *intrusion detection*.
- **Compliance Imperative:** The `v0.4` ICDCS manuscript must foreground **distributed-systems mechanics** (decentralized client-side drift voting, server-side Byzantine-resilient quorum veto and 4-tier aggregation, zero-downlink stationary round suppression / `100%` communication & compute savings under `E6-S0`, and distributed evaluation-protocol integrity) rather than framing the paper solely as an ML classifier study.

---

## 5. Compliance Summary Verdict

- **Formatting & Page Budget:** **ACTION REQUIRED** (must compress from ~`13–15` estimated pages to `<= 11` pages total including references and AI disclosure).
- **Double-Blind Anonymity:** **ACTION REQUIRED** (remove internal project codes and withhold identifying GitHub URLs).
- **Use of AI Disclosure:** **READY TO INTEGRATE** (inventory drafted in `GAP_5_AI_DISCLOSURE_INVENTORY.md`; must be placed inside the 11-page limit).
- **Distributed-Systems Scope Alignment:** **ACTION REQUIRED** (reframe title, abstract, and §1 around federated distributed-systems control and auditing; see [`GAP_5_ICDCS_SCOPE_FIT.md`](GAP_5_ICDCS_SCOPE_FIT.md)).
