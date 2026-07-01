"""
Agendas Audiencias, modelos
"""

import uuid
from typing import List

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from pjecz_lira_cli_typer.utils.database import Base


class AgenAudiencia(Base):
    """AgenAudiencia"""

    # Nombre de la tabla
    __tablename__ = "agen_audiencias"

    # Clave primaria
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Clave foránea
    autoridad_id: Mapped[int] = mapped_column(ForeignKey("autoridades.id"))
    autoridad: Mapped["Autoridad"] = relationship(back_populates="agen_audiencias")

    # Columnas
    numero_expediente: Mapped[str] = mapped_column(String(32))
    sala: Mapped[str] = mapped_column(String(256))
    tipo_audiencia: Mapped[str] = mapped_column(String(256))
    fecha: Mapped[datetime]
    hora_inicio: Mapped[time]
    hora_finalizacion: Mapped[time]

    # @property
    def autoridad_clave(self):
        """Clave de la autoridad"""
        return self.autoridad.clave

    # @property
    def autoridad_descripcion(self):
        """Descripcion de la autoridad"""
        return self.autoridad.descripcion

    # @property
    def autoridad_descripcion_corta(self):
        """Descripcion corta de la autoridad"""
        return self.autoridad.descripcion_corta

    def __repr__(self):
        """Representación"""
        return f"<AgenAudiencia {self.numero_expediente}>"
