"""
Agendas Sistemas, modelos
"""

import uuid
from typing import List

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from pjecz_lira_cli_typer.utils.database import Base


class AgenSistema(Base):
    """AgenSistema"""

    # Nombre de la tabla
    __tablename__ = "agen_sistemas"

    # Clave primaria
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Columnas
    clave: Mapped[str] = mapped_column(String(16), unique=True)
    descripcion: Mapped[str] = mapped_column(String(256))
    api_key: Mapped[str] = mapped_column(String(128))
    obtener_audiencias_pantalla_url: Mapped[str] = mapped_column(String(512))
    obtener_audiencias_fecha_url: Mapped[str] = mapped_column(String(512))

    # Hijo
    autoridades: Mapped[List["Autoridad"]] = relationship(back_populates="agen_sistema")

    def __repr__(self):
        """Representación"""
        return f"<AgenSistema {self.clave}>"
