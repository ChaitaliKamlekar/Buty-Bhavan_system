from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./buty_bhavan.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Unit(Base):
    __tablename__ = "units"

    id = Column(Integer, primary_key=True, index=True)
    floor = Column(String)           # Ground Floor, First Floor, Terrace
    unit_no = Column(String)         # Shop 1, Office 2, Hall
    occupant_name = Column(String)   # Savadia, VACANT, etc.
    business_type = Column(String)   # Street Vendor, Retail, Office
    area_sqft = Column(Integer)      # 20, 1000, 5500
    agreement_type = Column(String)  # LICENSEE, LEASE/RENT NOTE, Owner
    monthly_rent = Column(Float)     # 3000, 10000, 275625
    payment_mode = Column(String)    # Cash, Bank, -
    status = Column(String)          # Paid, Pending, Vacant, Owner

Base.metadata.create_all(bind=engine)