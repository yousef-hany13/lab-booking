# LABBOOK — Editorial Visual System Guide

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Demonstration, and Measurement Coordination)  
**Scope:** Visual standards for the 8-page A4 report (`deliverables/LABBOOK_Final_Report.pdf`), the 17-slide 16:9 presentation (`deliverables/LABBOOK_Final_Presentation.pptx`), the Team Speaker Guide (`deliverables/LABBOOK_Team_Speaker_Guide.pdf`), and all A4 documentation PDFs packaged under `deliverables/Hadi_Nossair_Final_Deliverables/`.

---

## 1. Visual Style

The project uses a clean dark-navy engineering editorial style inspired by technical annual reports and Swiss grid layouts:
- **Cover Page & Slides:** Deep Navy (`#071426`) background, Midnight Blue (`#0D2745`) content panels, Electric Cyan (`#00C8FF`) highlights, and crisp Ice White (`#EAF4FF`) text.
- **Report Interior (Pages 2–8):** White (`#FFFFFF`) background with dark slate body text (`#182230`), Midnight Blue table headers, and thin light-blue dividers (`#D6E2EE`) for clear screen and print reading.

---

## 2. Color Palette

| Role | Color Name | Hex Code | Usage |
|---|---|---|---|
| Primary Dark | Deep Navy | `#071426` | Cover page, slide background, main report headings |
| Surface | Midnight Blue | `#0D2745` | Content cards, table headers, callout panels |
| Primary Accent | Electric Cyan | `#00C8FF` | Section dividers, highlights, active chart series |
| Secondary Accent | Tech Blue | `#65AFFF` | Secondary chart bars, metadata labels |
| Light Text | Ice White | `#EAF4FF` | Text on dark backgrounds, subtle table row tint |
| Body Text (Print) | Slate Ink | `#182230` | Main report body copy on white pages |
| Muted Text | Steel Gray | `#56677D` | Captions, page footers, footnotes |
| Verified Badge | Emerald | `#17613B` | `[Verified Execution]` and verified metrics |
| Limitation / Note | Amber | `#9A6700` | `VERIFIED WITH LIMITATION` and evidence availability notes |
| Security Advisory | Crimson | `#9A3A2A` | Redacted security findings |

---

## 3. Typography & Layout Rules

- **Headings & Body:** `Segoe UI` (or `Inter`) — bold headings, regular body (`9pt` in the A4 report, `11–13pt` on slides).
- **Commands, File Paths & IPs:** `Consolas` (or `JetBrains Mono`) in monospace pills.
- **Report Layout (A4, `210 mm × 297 mm`):** Fixed 8-page ceiling, `13–14 mm` margins, Swiss two-column grids, running section header and `Page X of 8` footer on Pages 2–8, maximum 2–3 visuals per page.
- **Presentation Layout (16:9, `13.333 in × 7.5 in`):** `0.55 in` safe margins, concise bullet points, native aspect-ratio images (never stretched), and clean slide footers.

---

## 4. Strict Visual Labeling Rules

Every figure in the report and presentation must state its exact source tier:
- **Tier A — Real Project Evidence:** `Figure N [Verified Execution — EV-SX-XX]: ...` (used for real terminal captures, browser screenshots, and verified data plots).
- **Tier B — Conceptual Artwork:** `Figure N [Conceptual Illustration — AST-XX]: ...` (used only for the 12 images in `docs/assets/images/`). Conceptual artwork is never used to prove that a deployment ran or passed a test.
- **Evidence Outcomes in Tables:** Use only four clear labels in Table 7: `VERIFIED`, `VERIFIED WITH LIMITATION`, `NOT APPLICABLE`, and `NOT AVAILABLE`.
