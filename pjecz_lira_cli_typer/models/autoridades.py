"""
Autoridades, modelos
"""

import uuid
from typing import List, Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from pjecz_lira_cli_typer.utils.database import Base


class Autoridad(Base):
    """Autoridad"""

    # Nombre de la tabla
    __tablename__ = "autoridades"

    # Clave primaria
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Claves foráneas
    agen_sistema_id: Mapped[int] = mapped_column(ForeignKey("agen_sistemas.id"))
    agen_sistema: Mapped["AgenSistema"] = relationship(back_populates="autoridades")
    distrito_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("distritos.id"))
    distrito: Mapped["Distrito"] = relationship(back_populates="autoridades")
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id"))
    materia: Mapped["Materia"] = relationship(back_populates="autoridades")
    # siga_sistema_id: Mapped[int] = mapped_column(ForeignKey("siga_sistemas.id"))
    # siga_sistema: Mapped["SigaSistema"] = relationship(back_populates="autoridades")

    # Columnas
    clave: Mapped[str] = mapped_column(String(16), unique=True)
    descripcion: Mapped[str] = mapped_column(String(256))
    descripcion_corta: Mapped[str] = mapped_column(String(64))
    es_jurisdiccional: Mapped[bool] = mapped_column(default=False)
    es_activo: Mapped[bool] = mapped_column(default=True)
    tablero_icono: Mapped[Optional[str]] = mapped_column(String(64))
    saji_autoridad_id: Mapped[Optional[int]]

    # Hijos
    agen_audiencias: Mapped[List["AgenAudiencia"]] = relationship(back_populates="autoridad")
    # siga_expedientes: Mapped[List["SigaExpediente"]] = relationship(back_populates="autoridad")
    # usuarios: Mapped[List["Usuario"]] = relationship("Usuario", back_populates="autoridad")

    @property
    def distrito_clave(self):
        """Clave del distrito"""
        return self.distrito.clave

    @property
    def distrito_nombre(self):
        """Nombre del distrito"""
        return self.distrito.nombre

    @property
    def distrito_nombre_corto(self):
        """Nombre corto del distrito"""
        return self.distrito.nombre_corto

    # @property
    def materia_clave(self):
        """Clave de la materia"""
        return self.materia.clave

    # @property
    def materia_nombre(self):
        """Nombre de la materia"""
        return self.materia.nombre

    def __repr__(self):
        """Representación"""
        return f"<Autoridad {self.clave}>"
