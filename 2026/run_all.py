import subprocess
import sys
import time
from pathlib import Path

base_folder = Path(__file__).parent
day_folders = sorted((folder for folder in base_folder.glob("d*") if (folder / "code.py").exists()),
                     key=lambda folder: int(folder.name[1:]))

timings = []
for day_folder in day_folders:
    print(f"=== {day_folder.name} ===")
    start_time = time.perf_counter()
    result = subprocess.run([sys.executable, "code.py"], cwd=day_folder, capture_output=True, text=True)
    elapsed = time.perf_counter() - start_time
    print(result.stdout + result.stderr, end="")
    timings.append((day_folder.name, elapsed, result.returncode))

print("\n=== Zeiten ===")
total_time = 0
for day_name, elapsed, return_code in timings:
    print(f"{day_name:>4}  {elapsed:8.3f} s" + ("  FEHLER" if return_code else ""))
    total_time += elapsed
print(f"Gesamt {total_time:8.3f} s")
