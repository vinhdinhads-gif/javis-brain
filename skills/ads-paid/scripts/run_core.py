"""Run claude-ads-core from this skill folder, no install needed."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from claude_ads_core.cli import main

raise SystemExit(main())
