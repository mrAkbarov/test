from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from models.base import Model


class Region(Model):
    name: Mapped[str] = mapped_column(String(255))
    districts: Mapped[list['District']] = relationship('District', back_populates='region')


class District(Model):
    name: Mapped[str] = mapped_column(String(255))
    region_id: Mapped[int] = mapped_column(ForeignKey('regions.id'))
    region: Mapped['Region'] = relationship('Region', back_populates='districts')