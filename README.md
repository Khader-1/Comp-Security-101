# Comp-Security-101

Coursework for **Computer Security 101** — malware analysis and reverse engineering.

Each deliverable is written as a self-contained HTML report and exported to PDF. The PDFs render
directly in GitHub, so they are the easiest way to read anything here.

| Deliverable | Read | Source |
| --- | --- | --- |
| HW1 — Basic Static Analysis of Two Samples | [PDF](HW1/HW1.pdf) | [HTML](HW1/HW1.html) · [decompiled payloads](HW1/samples) |
| HW2 — Malware Analysis & Reverse Engineering | [PDF](HW2/HW2.pdf) | [HTML](HW2/HW2.html) |
| Final Project — Analyzing a Suspicious Sample & Building IOCs | [PDF](FinalProject/FinalProject.pdf) | [HTML](FinalProject/FinalProject.html) · [YARA rule](FinalProject/MA_Advanced_Lab_Sample.yar) |

---

## HW1 — Basic Static Analysis of Two Samples

Static analysis of two PyInstaller-packed Windows executables, unpacked with `pyinstxtractor` and
decompiled back to Python source.

📄 **[Read the report (PDF)](HW1/HW1.pdf)**

**Sample 1 — `BasicAnalysis_LabSample1.exe`**

1. File identification
2. PE sections
3. Imports — and why they mislead
4. Where the file really lives — the appended archive
5. Decompiled payload — [`basic1_decompiled.py`](HW1/samples/basic1_decompiled.py)
6. Indicators & verdict

**Sample 2 — `BasicAnalysis_LabSample2.exe`**

1. File identification
2. Sections & imports
3. Decompiled payload — [`basic2_decompiled.py`](HW1/samples/basic2_decompiled.py)
4. Verdict

Both samples are built to look hostile on a surface scan — hardcoded fake C2 URLs, `Run`-key
persistence strings, encoded-PowerShell fragments, and injection-style API names — while the code
that would use them is either absent or never called. The report walks through why the import table
and string dump mislead, and what the decompiled source actually does.

## Final Project — Analyzing a Suspicious Sample & Building IOCs

Full static and dynamic analysis of a Go-based Windows PE sample in an isolated VM, ending in a
YARA detection rule.

📄 **[Read the report (PDF)](FinalProject/FinalProject.pdf)**

1. Lab environment
2. Static analysis
3. Dynamic analysis
4. Code-level analysis
5. Indicators of compromise
6. YARA rule
7. Conclusion

**Tooling:** PEStudio, Detect It Easy, x32dbg, Process Explorer, Process Monitor, Regshot / WinMerge,
Wireshark, FakeNet-NG, YARA.

The detection rule is committed separately as
[`MA_Advanced_Lab_Sample.yar`](FinalProject/MA_Advanced_Lab_Sample.yar) so it can be run directly:

```
yara64.exe -s MA_Advanced_Lab_Sample.yar <path-to-sample>
```

## HW2 — Malware Analysis & Reverse Engineering

📄 **[Read the report (PDF)](HW2/HW2.pdf)**

- **Module 01 — Windows API & System Calls:** API analysis inside a static disassembler (IDA Pro)
- **Module 02 — Registry Modification:** practical hunt with Sysinternals Autoruns
- **Module 03 — Process Control:** comparative architectural analysis

---

## Repository layout

```
HW1/
  HW1.pdf                       rendered report
  HW1.html                      report source
  samples/                      decompiled payload sources
HW2/
  HW2.pdf                       rendered report
  HW2.html                      report source
  images/                       figures
FinalProject/
  FinalProject.pdf              rendered report
  FinalProject.html             report source
  MA_Advanced_Lab_Sample.yar    YARA detection rule
  images/                       figures
```

## Note on the samples

Every analysed binary is a **course-provided lab sample that simulates** malicious behaviour. The
HW1 samples print their own activity and write a `README_SAFE_SAMPLE.txt`; the Final Project sample
checks in against `127.0.0.1` and writes marker files under a temp directory. None of them persist,
replicate, exfiltrate, or contact a real host.

**No executables are included in this repository** — only the written analysis, the decompiled
Python sources, and the YARA rule. Unpacked PyInstaller trees (`*_extracted/`) are likewise excluded,
since they are just bundled CPython runtime and standard-library bytecode.
