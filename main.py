from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, Unit

app = FastAPI(title="Buty Bhavan Property & Rent System")

# Static aur Templates mount
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Request Models
class LoginRequest(BaseModel):
    username: str
    password: str

class UnitCreate(BaseModel):
    floor: str
    unit_no: str
    occupant_name: str
    business_type: str
    area_sqft: int
    agreement_type: str
    monthly_rent: float
    payment_mode: str
    status: str

# Routes
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request, "index.html")

@app.post("/api/login")
async def login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        return {"status": "success", "token": "buty_admin_token_2026"}
    raise HTTPException(status_code=401, detail="Invalid Username or Password")

@app.get("/api/units")
async def get_units(db: Session = Depends(get_db)):
    return db.query(Unit).all()

@app.post("/api/units")
async def add_unit(unit: UnitCreate, db: Session = Depends(get_db)):
    new_unit = Unit(**unit.model_dump())
    db.add(new_unit)
    db.commit()
    db.refresh(new_unit)
    return new_unit

@app.put("/api/units/{unit_id}/pay")
async def mark_paid(unit_id: int, db: Session = Depends(get_db)):
    unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
    unit.status = "Paid"
    db.commit()
    return {"status": "success"}

@app.put("/api/units/reset-month")
async def reset_month(db: Session = Depends(get_db)):
    # Saare Paid units ko naye mahine ke liye Pending kar dega (Vacant/Owner waise hi rahenge)
    db.query(Unit).filter(Unit.status == "Paid").update({"status": "Pending"})
    db.commit()
    return {"status": "success"}

@app.delete("/api/units/{unit_id}")
async def delete_unit(unit_id: int, db: Session = Depends(get_db)):
    unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
    db.delete(unit)
    db.commit()
    return {"status": "success"}