from app.db.database import Base
from app.db.database import engine

from app.models.property import Property

Base.metadata.create_all(bind=engine)

print("Base créée avec succès")