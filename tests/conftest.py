import sys
from pathlib import Path

# Make hook modules importable by name (e.g., `import _common`)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".claude" / "hooks"))
