import typer
from alembic import command
from alembic.config import Config

cli = typer.Typer()
alembic_cfg = Config("alembic.ini")


@cli.command()
def migrate(m: str = "auto migration"):
    """Create a new migration"""
    command.revision(alembic_cfg, message=m, autogenerate=True)


@cli.command()
def upgrade():
    """Apply migrations"""
    command.upgrade(alembic_cfg, "head")


@cli.command()
def downgrade():
    """Revert migrations"""
    command.downgrade(alembic_cfg, "-1")


if __name__ == "__main__":
    cli()
