import requests
import os
import subprocess

# -----------------------------
# Config
# -----------------------------
REMOTE_URL = "https://raw.githubusercontent.com/hardiksinh-13/upagrade/refs/heads/main/core.py"
LOCAL_FILE = "advancetwo"

# -----------------------------
# Function to check and update core.py
# -----------------------------
def check_update():
    try:
        r = requests.get(REMOTE_URL, timeout=10)
        if r.status_code == 200:
            remote_code = r.text
            if os.path.exists(LOCAL_FILE):
                with open(LOCAL_FILE, "r", encoding="utf-8") as f:
                    local_code = f.read()
            else:
                local_code = ""
            if remote_code != local_code:
                with open(LOCAL_FILE, "w", encoding="utf-8") as f:
                    f.write(remote_code)
                print("✅ core.py updated to latest version!")
    except Exception as e:
        print("⚠️ Update failed:", e)

# -----------------------------
# Function to run core.py
# -----------------------------
def run_core():
    subprocess.call(["python", LOCAL_FILE])

# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    check_update()
    run_core()
