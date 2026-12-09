"""Run the exact checks; stop immediately on a failed assertion."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = (
    'quarter_certificate.py',
    'local_profile.py',
    'pearson_audit.py',
    'finite_audit.py',
    'certify_refinements.py',
)

if __name__ == '__main__':
    for name in SCRIPTS:
        print('\nRUNNING', name, flush=True)
        subprocess.run([sys.executable, str(ROOT / name)], cwd=ROOT, check=True)
    print('\nAll exact audits passed. The target independence theorem remains unproved.')
