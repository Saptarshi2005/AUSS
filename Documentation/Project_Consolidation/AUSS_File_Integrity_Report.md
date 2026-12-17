# AUSS File Integrity Verification Report

- **Verification Timestamp**: 2026-12-10T11:44:25+05:30
- **Organized Project Directory**: `/Users/saptarshimajumder/Desktop/AUSS`
- **Source Archive Directory**: `/Users/saptarshimajumder/Projects/AUSS_Document_Archive`
- **External HDD Exclusion**: `/Volumes/EXTERNAL HDD/` disconnected and never accessed (`Volumes=['Macintosh HD', 'Recovery']`).

## Summary Metrics (Prior to Final Documentation Files)
- **Organized Files Verified**: `1423` files (`575,662,410` bytes / `548.99 MiB`)
- **PDF Readability Check (`pymupdf`)**: `87` passed, `0` errors
- **OOXML Structure & CRC Check (`zipfile.testzip` + `python-docx`/`openpyxl`)**: `80` passed, `2` anomalies
- **ZIP Archive Integrity (`zipfile.testzip`)**: `11` passed, `0` errors (plus all 6 extracted ZIPs verified for path traversal, symlinks, hardlinks, and case-insensitive collisions)
- **SQLite Integrity (`PRAGMA integrity_check` read-only)**: `2` passed (`ok`), `0` errors
- **Legitimate Zero-Byte Files**: `4` (`.gitkeep` markers in `Mission Control Website/.../storage/{recordings,missions,exports,logs}/.gitkeep`)

## Integrity Findings & Warnings
1. **OOXML Embedded Part Content-Type Warning (Preserved Unchanged)**:
   - `Diagram/AUSS_Engineering_Concept_Diagrams.docx` (and its identical copy inside `Mission Control Website/.../reference_docs/Funds/fund doc for IT companies /AUSS_Engineering_Concept_Diagrams.docx`): ZIP CRC check passed, but `python-docx` reported `no content type for partname '/word/media/b13ea498c8530b8d38d072b3289e6917fe071d06.undefined' in [Content_Types].xml`. Preserved verbatim without auto-repair.
2. **Deferred Actively Open Word File**:
   - `/Users/saptarshimajumder/Desktop/AUSS.docx` had active Word lock `~$AUSS.docx`, running `Microsoft Word` process, and changing disk size (`35,597` -> `24,938` -> `27,248` bytes). Deferred cleanly without touching original or lock file.
3. **Skipped Dependency Symlinks**:
   - `26` symbolic links inside `/Users/saptarshimajumder/Desktop/AUSS Mission Control Center Dashboard ./node_modules/.bin/*` were skipped without following during Stage B archive copying.
4. **Git LFS Verification**:
   - All `9` Git LFS pointers in `main` (`0121aba`) and the earlier `auss_control.db` LFS pointer in `dc63477` were fetched and verified against their exact SHA-256 object identifiers (`0` incomplete LFS pointers).
5. **Principal Name Verification**:
   - Verified `DR. PARTHA SARKAR` appears in `Paper/Patents/Autonomous Underwater Surveillance Drone (AUSD)_Patent_Publication_202631069434A.pdf`; no conflicting Principal name was detected in the scanned text of currently recovered files (cloud/ChatGPT documents remain pending verification).
6. **Important Scope Caveat**:
   - SHA-256 and format readability checks confirm byte-level copy consistency and file readability; they do **not** certify engineering correctness or manufacturing readiness of any CAD, PCB, or firmware asset.
