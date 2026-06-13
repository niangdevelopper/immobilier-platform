from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.db.database import Base


class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)

    reference = Column(String, unique=True)

    title = Column(String)

    description = Column(String)

    price = Column(Float)

    type = Column(String)

    surface = Column(Float)

    rooms = Column(Integer)

    status = Column(String)