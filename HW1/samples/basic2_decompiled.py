# uncompyle6 version 3.9.1
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.12.3 (main, May 16 2024, 02:07:31) [Clang 15.0.0 (clang-1500.1.0.2.5)]
# Embedded file name: basic2.py
import base64, zlib, hashlib, sys
DECOY_IOCS = [
 'http://update-checker.example.invalid/gate.php', 
 'https://cdn-driver-sync.example.invalid/api/v2/task', 
 'HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\OneDriveUpdate', 
 'HKLM\\SYSTEM\\CurrentControlSet\\Services\\WinTelemetry', 
 'powershell.exe -NoP -W Hidden -EncodedCommand', 
 'cmd.exe /c schtasks /create /sc minute /mo 5', 
 'Global\\{3F2504E0-4F89-11D3-9A0C-0305E82C3301}', 
 'AppData\\Roaming\\Microsoft\\Windows\\Templates\\cache.bin', 
 'Mozilla/5.0 Windows NT 10.0 Win64 x64', 
 'POST /submit.php HTTP/1.1', 
 'Content-Type: application/octet-stream', 
 'X-Session-ID:', 
 'wallet.dat', 
 'Login Data', 
 'Cookies', 
 'NTUSER.DAT']
FAKE_IMPORT_HINTS = [
 'CreateRemoteThread', 
 'VirtualAllocEx', 
 'WriteProcessMemory', 
 'RegSetValueExW', 
 'InternetOpenUrlW', 
 'CryptAcquireContextW', 
 'IsDebuggerPresent', 
 'CheckRemoteDebuggerPresent', 
 'GetProcAddress', 
 'LoadLibraryA']
CONFIG_BLOB = "eJw9kE1rwzAMhv+K0WtAotJOvhswjDHQGsYulrQ9mAq2sC1kN21D//0sbaednYQfIh8pQb7pdyRn29OTV6gJx+owjxrWKW0lCOVGtxgyKk/7CpJ8GxZq1EKn88vUJpqq4Y65J26Kp4jRJ37bTXOdx29upcOCuLRJzTJxAqEVnp3vEUx+W8gIEYoaYzwRar0hKHgqFfIR79e+iM7D/vqNKe8xqR0Qh68mRs+N6QAzueR85H0K1xOCduYm3sWWn4IGqRIm8LkKuzdZUzWli8ry8SA+g8s60tGHPkiC0q2I8V1J9kFZVZpvq7AVe8pKfDwjdC6n9zz8AbD1PFs="
XOR_KEY = 55

def _dead_code_persistence():
    """
    Dead code. Not called.
    Exists only to create suspicious static indicators.
    """
    fake_command = "reg add HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run /v OneDriveUpdate /t REG_SZ /d malware.exe /f"
    return fake_command


def _dead_code_injection():
    """
    Dead code. Not called.
    Exists only to create suspicious static indicators.
    """
    api_sequence = [
     "OpenProcess",
     "VirtualAllocEx",
     "WriteProcessMemory",
     "CreateRemoteThread"]
    return "::".join(api_sequence)


def _dead_code_exfiltration():
    """
    Dead code. Not called.
    Exists only to create suspicious static indicators.
    """
    fake_targets = [
     "%USERPROFILE%\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\Login Data",
     "%USERPROFILE%\\AppData\\Roaming\\Mozilla\\Firefox\\Profiles",
     "%APPDATA%\\FileZilla\\recentservers.xml"]
    return fake_targets


def decode_config_for_lab_only():
    """
    This function decodes fake configuration data.
    It does not connect anywhere.
    It does not execute commands.
    """
    compressed = base64.b64decode(CONFIG_BLOB)
    raw = zlib.decompress(compressed)
    decoded = bytes([b ^ XOR_KEY for b in raw])
    return decoded.decode("utf-8", errors="replace")


def calculate_sample_hash():
    try:
        with open(sys.argv[0], "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except Exception:
        return "hash_unavailable"


def main():
    print("Static Challenge 02")
    print("This sample is safe and intended for static analysis only.")
    print("SHA256:", calculate_sample_hash())


if __name__ == "__main__":
    main()

# okay decompiling BasicAnalysis_LabSample2.exe_extracted/basic2.pyc
