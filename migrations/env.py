from alembic import context
from app.db import get_engine


def run_migrations_online():
    engine = get_engine()

    with engine.connect() as connection:
        context.configure(connection=connection)

        with context.begin_transaction():
            context.run_migrations()

    engine.dispose()


if context.is_offline_mode():
    context.configure(
        dialect_name="postgresql",
        literal_binds=True,
    )

    with context.begin_transaction():
        context.run_migrations()
else:
    run_migrations_online()