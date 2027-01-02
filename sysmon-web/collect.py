#!/usr/bin/env python3
"""macOS 시스템 정보를 수집해 data.json 으로 저장한다."""
import json
import subprocess
import shutil
from datetime import datetime

BREW_BIN = "/Users/iyong-geon/homebrew/bin"


def run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return out.stdout.strip()
    except Exception:
        return ""


def get_cpu_temp():
    exe = shutil.which("osx-cpu-temp")
    if not exe:
        # brew 사용자 폴더 경로 fallback
        import os
        cand = os.path.join(BREW_BIN, "osx-cpu-temp")
        if os.path.exists(cand):
            exe = cand
    if not exe:
        return "N/A"
    out = run([exe])
    return out if out else "N/A"


def get_disk():
    # df -k / 결과의 두 번째 줄: filesystem, size, used, avail, ...
    out = run(["df", "-k", "/"])
    lines = out.splitlines()
    if len(lines) < 2:
        return {"total": "N/A", "avail": "N/A", "used_percent": 0}
    parts = lines[1].split()
    # parts: Filesystem 1K-blocks Used Available Capacity ...
    total_k = int(parts[1])
    used_k = int(parts[2])
    avail_k = int(parts[3])
    pct = round(used_k / total_k * 100, 1)
    to_gb = lambda k: f"{k / 1024 / 1024:.1f} Gi"
    return {"total": to_gb(total_k), "avail": to_gb(avail_k), "used_percent": pct}


def get_apps():
    script = 'tell application "System Events" to get name of every process whose background only is false'
    try:
        subprocess.run(["osascript", "-e", 'tell application "System Events" to launch'], timeout=5)
    except Exception:
        pass
    out = run(["osascript", "-e", script])
    if not out:
        return []
    return [a.strip() for a in out.split(",") if a.strip()]


def main():
    disk = get_disk()
    data = {
        "cpu_temp": get_cpu_temp(),
        "disk_total": disk["total"],
        "disk_avail": disk["avail"],
        "disk_used_percent": disk["used_percent"],
        "apps": get_apps(),
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("data.json 생성 완료:")
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
