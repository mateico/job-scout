from pathlib import Path

from alembic.command import upgrade
from alembic.config import Config

from job_scout.settings import settings


def test_alembic_upgrade_head_runs_cleanly(tmp_path, monkeypatch):
    db_path = tmp_path / "migrations_smoke.db"
    monkeypatch.setattr(settings, "database_url", f"sqlite:///{db_path}")

    backend_root = Path(__file__).parent.parent
    config = Config(str(backend_root / "alembic.ini"))
    config.set_main_option("script_location", str(backend_root / "alembic"))

    upgrade(config, "head")

    assert db_path.exists()
