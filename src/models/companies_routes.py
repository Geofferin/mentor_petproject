from sqlalchemy import ForeignKey, Table, Column, Uuid

from src.models.base import Base


companies_routes = Table(
    'companies_routes',
    Base.metadata,
    Column('company_id', Uuid, ForeignKey('companies.id'), primary_key=True),
    Column('route_id', Uuid, ForeignKey('routes.id'), primary_key=True),)
