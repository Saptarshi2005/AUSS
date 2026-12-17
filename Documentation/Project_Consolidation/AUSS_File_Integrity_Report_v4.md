# AUSS File Integrity Verification Report (v4 — Post Gmail Collection)

- **Report Timestamp**: 2026-12-10T21:22:00+05:30
- **Organized Project Directory**: `/Users/saptarshimajumder/Desktop/AUSS`
- **Source Archive Directory**: `/Users/saptarshimajumder/Projects/AUSS_Document_Archive` (`16,531` files, `1,034,824,559` bytes)
- **Phase I, II & III Master ZIP Baselines Preserved Unchanged**:
  - `AUSS_Master_Project_Archive.zip`: `bd13f90cbb17494accd326fedb27a60ee4123cd75bd58d2d2556ace7d2e72eb6`
  - `AUSS_Master_Project_Archive_v2.zip`: `5d7259335f5e2e9ce5daace71e0aa6a60423d8cc28905bdbd5039272c48d02ff`
  - `AUSS_Master_Project_Archive_v3.zip`: `58b99f4bd244edcbba4ef4807a0349fd1bee98a12ab055f24294c10b108ce8f8`
- **Affected External HDD**: `/Volumes/EXTERNAL HDD/` physically disconnected (`VOLUMES: ['Macintosh HD', 'Recovery']`) and never accessed.

## Phase IV Gmail Verification Summary
- **28 Relevant Gmail Attachments Preserved in `AUSS_Document_Archive/Gmail/`**: All 28 exclusively copied (`open(..., "xb")` + `O_NOFOLLOW`) with zero source/destination SHA-256 or byte-size mismatches. One unrelated attachment (`19d2440606672276/JISTech-2K26_ProjectProposalFormat.docx`, "Smart Home Automation" by Shuvayan Sarkar) was excluded from `Desktop/AUSS/` and `Archive/`.
- **16 Unique New Files Integrated into `Desktop/AUSS/`**:
  - `Official Documents for College/AUSS_Official_MoM_16_Nov_2026_Revised.pdf` (`242,943` B, 4 pp, `Draft v3.1`, SHA-256 `152e338323bc7c7c...`) — resolves **MAN-01**; identical copy verified in both `1a1ed73660748979` (`moumita.pal@jiscollege.ac.in`, `head_ece.jisce@jisgroup.org`) and `1a1ed651682822ab` (`barnali.kundu@gnit.ac.in`).
  - `Research and References/VN-100 Purchasing Guide_R7.pdf` (`537,549` B, 2 pp).
  - `Official Documents for College/(AUSD)- Project Brief.pdf` (`80,739` B, 1 p).
  - `Official Documents for College/Earlier_AUSD_2026_Institutional/application .pdf` (`92,780` B, 1 p).
  - `Official Documents for College/Earlier_Proposals_2026_03/JISTech-2K26_ProjectProposalFormat (2).docx` (`201,436` B, 3 tables).
  - `Official Documents for College/FOSET_16th_Academic_Meet_2026/` (5 PDFs: `REGISTRATION FORM_26.pdf`, `AUSD.pdf`, `ROOM WISE PROGRAMME-PARTICIPANT.pdf`, `MODEL_PRIZE-16TH ACADEMIC MEET.pdf`, `PRIZE_MODEL-16TH ACADEMIC MEET.pdf`).
  - `Progress Reports/AUSD_ICICET_2026/`: `Gmail_2026-05-03_173101B/AUSD Project Report - ICICET 2026.docx` (`173,101` B, distinct from existing `10,624` B V1) and `Gmail - Selection for Best Student Project Award – ICICET 2026 _ Congratulations.PDF` (`187,436` B, 2 pp).
  - `Paper/AUSD_ICICET_2026/ASPICICET2026147.pdf` (`233,306` B, 1 p).
  - `Paper/AUSD_Manuscript_Revisions_2026_02/`: 3 earlier manuscript revisions (`202,752` B `.doc`, `613,341` B `.docx`, `619,416` B `(1).docx`).
- **Provenance Confirmations**:
  - `1a1ed651682822ab/AUSS_PCB_Design_Fabrication_Assembly_BringUp_Package_RevA.pdf` (`8,278,190` B, SHA-256 `62639137b94927b7...`) confirmed byte-identical to Phase III Google Drive copy.
  - `1a0bde*` Sponsorship attachments (`4` files) confirmed identical filenames/sizes to already archived Drive/GitHub copies.
- **Format Readability (`pymupdf` / `python-docx` / OLE2)**: All PDFs parsed without errors; all `.docx` ZIP containers passed `zipfile.testzip()` and parsed cleanly; legacy `.doc` passed OLE2 header check (`d0cf11e0a1b11ae1`).
- **Unchanged Special Cases**: `/Users/saptarshimajumder/Desktop/AUSS.docx` remains actively open in Microsoft Word (`23,283` B, `~$AUSS.docx` `162` B) and deferred; `AUSS_Engineering_Concept_Diagrams.docx` remains preserved unchanged with its pre-existing `[Content_Types].xml` warning.
