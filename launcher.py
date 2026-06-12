import subprocess
import sys

if sys.platform == "win32":
    subprocess.Popen(
        'start "" /max cmd /k python main.py',
        shell=True
    )