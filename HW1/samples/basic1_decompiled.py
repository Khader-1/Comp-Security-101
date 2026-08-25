# uncompyle6 version 3.9.1
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.12.3 (main, May 16 2024, 02:07:31) [Clang 15.0.0 (clang-1500.1.0.2.5)]
# Embedded file name: basic1.py
import os, sys, time, socket, hashlib, base64, platform, getpass
from pathlib import Path
from datetime import datetime
SUSPICIOUS_STRINGS = [
 'http://c2.example.invalid/api/checkin', 
 'HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\WindowsUpdate', 
 'powershell -nop -w hidden -enc', 
 'cmd.exe /c whoami', 
 'Global\\LAB_SAMPLE_MUTEX', 
 'invoice_payload.dat', 
 'keylogger_config.json']

def sha256_self():
    try:
        with open(sys.argv[0], "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except Exception as e:
        try:
            return f"hash_error: {e}"
        finally:
            e = None
            del e


def write_lab_files(workdir: Path):
    workdir.mkdir(parents=True, exist_ok=True)
    fake_payload = base64.b64encode(b'This is not malware. This is a lab payload.').decode()
    report = f"\n=== Basic Analysis Lab Sample ===\nTimestamp: {datetime.now().isoformat()}\nUsername: {getpass.getuser()}\nHostname: {platform.node()}\nOS: {platform.platform()}\nPython: {platform.python_version()}\nSelf SHA256: {sha256_self()}\n\nFake C2:\nhttp://c2.example.invalid/api/checkin\n\nFake persistence path, NOT applied:\nHKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\WindowsUpdate\n\nFake encoded payload:\n{fake_payload}\n"
    (workdir / "analysis_report.txt").write_text(report, encoding="utf-8")
    (workdir / "invoice_payload.dat").write_text(fake_payload, encoding="utf-8")
    (workdir / "README_SAFE_SAMPLE.txt").write_text("This sample is safe. It does not persist, replicate, steal, encrypt, or delete files.\n",
      encoding="utf-8")


def local_beacon_simulation(workdir: Path):
    """
    Harmless local-only network simulation.
    It tries to connect to 127.0.0.1:4444.
    No external connection is made.
    """
    log_file = workdir / "network_simulation.log"
    try:
        with socket.create_connection(('127.0.0.1', 4444), timeout=2) as s:
            s.sendall(b'LAB_SAMPLE_BEACON\n')
            log_file.write_text("Connected to 127.0.0.1:4444\n", encoding="utf-8")
    except Exception as e:
        try:
            log_file.write_text(f"No local listener found. Error: {e}\n", encoding="utf-8")
        finally:
            e = None
            del e


def main():
    temp_dir = Path(os.getenv("TEMP", ".")) / "basic_analysis_lab"
    print("[LAB] Basic analysis sample started")
    print(f"[LAB] Working directory: {temp_dir}")
    write_lab_files(temp_dir)
    local_beacon_simulation(temp_dir)
    for i in range(5):
        print(f"[LAB] Simulated activity step {i + 1}/5")
        time.sleep(1)

    print("[LAB] Finished safely")


if __name__ == "__main__":
    main()

# okay decompiling BasicAnalysis_LabSample1.exe_extracted/basic1.pyc
