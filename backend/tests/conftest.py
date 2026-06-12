from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# The async engine is created when app.models.database is first imported, so the
# test database URL must be set before any `app.*` import in test modules.
_db_path = Path(tempfile.mkdtemp(prefix="kirana-test-")) / "kirana_test.db"
os.environ.setdefault("DATABASE_URL", f"sqlite+aiosqlite:///{_db_path.as_posix()}")
