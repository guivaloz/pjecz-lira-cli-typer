"""
Lira CLI Typer
"""

from typer import Typer

from pjecz_lira_cli_typer.commands.agen_audiencias import app as agen_audiencias_app

app = Typer()
app.add_typer(agen_audiencias_app, name="agen-audiencias")

if __name__ == "__main__":
    app()
