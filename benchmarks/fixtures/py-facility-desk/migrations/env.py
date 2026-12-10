# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from alembic import context
from sqlalchemy import engine_from_config, pool

from fdesk.config import settings
from fdesk.db import Base
import fdesk.main  # noqa: F401  (import every model)

config = context.config
config.set_main_option("sqlalchemy.url", settings.database_url)


def run() -> None:
    connectable = engine_from_config(config.get_section(config.config_ini_section), prefix="sqlalchemy.", poolclass=pool.NullPool)
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()


run()
