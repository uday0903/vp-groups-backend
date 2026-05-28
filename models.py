from sqlalchemy import Column, Integer, String, Text, Boolean, BigInteger, TIMESTAMP
from sqlalchemy.orm import declarative_base
from database import engine

Base = declarative_base()

class Plot(Base):
    __tablename__ = "plots"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    location = Column(String)
    price = Column(BigInteger)

    min_size_sqft = Column(Integer)   # ✅ MUST EXIST
    max_size_sqft = Column(Integer)   # ✅ MUST EXIST

    description = Column(Text)
    image_url = Column(Text)
    is_available = Column(Boolean)
    created_at = Column(TIMESTAMP)
Base.metadata.create_all(bind=engine)