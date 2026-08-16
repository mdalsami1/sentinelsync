import subprocess
import os
import sys

VAULT_USER = "sami"
VAULT_IP = "127.0.0.1"
KEY_PATH = os.path.expanduser("~/.ssh/id_sentinelsync")

def verify_connection():
    remote_command = "echo 'SentinelSync SSH Connection Successful: Host $(hostname) at $(date)'"
    
    ssh_cmd = [
        "ssh",
        "-i", KEY_PATH,
        "-o", "BatchMode=yes",
        "-o", "StrictHostKeyChecking=accept-new",  # Automatically trusts new host keys without prompting
        "-o", "ConnectTimeout=5",
        f"{VAULT_USER}@{VAULT_IP}",
        remote_command
    ]

    print(f"[*] Testing SSH connectivity to {VAULT_USER}@{VAULT_IP}...")
    
    try:
        result = subprocess.run(ssh_cmd, capture_output=True, text=True, check=True)
        print("[+] SUCCESS!")
        print(f"[*] Remote Output: {result.stdout.strip()}")
        return True
    except subprocess.CalledProcessError as e:
        print("[-] ERROR: Keyless authentication failed.")
        print(f"[-] Exit Code: {e.returncode}")
        print(f"[-] Error Log: {e.stderr.strip()}")
        return False

if __name__ == "__main__":
    success = verify_connection()
    sys.exit(0 if success else 1)