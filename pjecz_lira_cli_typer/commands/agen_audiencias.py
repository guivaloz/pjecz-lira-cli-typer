"""
Voceador commands
"""

import logging

import requests
from rich.console import Console
from typer import Option, Typer

from pjecz_lira_cli_typer.config.settings import get_settings

bitacora = logging.getLogger(__name__)
bitacora.setLevel(logging.INFO)
formato = logging.Formatter("%(asctime)s:%(levelname)s:%(message)s")
empunadura = logging.FileHandler("logs/voceador.log")
empunadura.setFormatter(formato)
bitacora.addHandler(empunadura)

app = Typer(name="voceador", help="Voceador commands")


@app.command()
def alimentar():
    """Alimentar la agenda del día."""
    console = Console()
    console.print("Pendiente alimentar la agenda del día.")


@app.command()
def mostrar():
    """Mostrar la agenda del día."""
    console = Console()
    console.print("Pendiente mostrar la agenda del día.")


@app.command()
def vocear(tiempo: str = ""):
    """Vocear las audiencias."""
    console = Console()
    console.print("Pendiente vocear las audiencias.")
