# Comp-Security-101

Coursework for **Computer Security 101** — malware analysis and reverse engineering.

Each deliverable is written as a self-contained HTML report and exported to PDF. The PDFs render
directly in GitHub, so they are the easiest way to read anything here.

| Deliverable | Read | Source |
| --- | --- | --- |
| Final Project — Analyzing a Suspicious Sample & Building IOCs | [PDF](FinalProject/FinalProject.pdf) | [HTML](FinalProject/FinalProject.html) · [YARA rule](FinalProject/MA_Advanced_Lab_Sample.yar) |
| HW2 — Malware Analysis & Reverse Engineering | [PDF](HW2/HW2.pdf) | [HTML](HW2/HW2.html) |

---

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
FinalProject/
  FinalProject.pdf              rendered report
  FinalProject.html             report source
  MA_Advanced_Lab_Sample.yar    YARA detection rule
  images/                       figures
HW2/
  HW2.pdf                       rendered report
  HW2.html                      report source
  images/                       figures
```

## Note on the sample

The analysed binary is a **course-provided lab sample that simulates** staged malware behaviour — it
checks in against `127.0.0.1` and writes marker files under a temp directory. It is not live malware,
and **no binary is included in this repository**; only the written analysis and the detection rule are
published here.
