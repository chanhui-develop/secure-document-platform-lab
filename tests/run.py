import subprocess
import sys
from pathlib import Path
subprocess.run([sys.executable,'web/manage.py','test','monitoring'],cwd=Path(__file__).resolve().parents[1],check=True)
