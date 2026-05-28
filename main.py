from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import text

from database import SessionLocal
from models import Plot

app = FastAPI()

# ✅ CORS FIX (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Enquiry(BaseModel):
    name: str
    phone: str
    message: str
    plot_id: int | None = None


@app.get("/")
def home():
    return {"message": "Backend running"}


@app.get("/plots")
def get_plots():
    db = SessionLocal()
    plots = db.query(Plot).all()

    return [
        {
            "id": p.id,
            "title": p.title,
            "location": p.location,
            "price": p.price,
            "min_size_sqft": p.min_size_sqft,
            "max_size_sqft": p.max_size_sqft,
            "description": p.description,
            "image_url": p.image_url
        }
        for p in plots
    ]


# ✅ FIXED API (accepts JSON)
from sqlalchemy import text


@app.post("/enquiry")
def create_enquiry(data: Enquiry):
    db = SessionLocal()

    db.execute(
        text("""
            INSERT INTO enquiries (name, phone, message, plot_id)
            VALUES (:name, :phone, :message, :plot_id)
        """),
        {
            "name": data.name,
            "phone": data.phone,
            "message": data.message,
            "plot_id": data.plot_id
        }
    )

    db.commit()
    return {"message": "Saved"}
   

@app.get("/enquiries")
def get_enquiries():
    db = SessionLocal()
    result = db.execute(text("SELECT * FROM enquiries ORDER BY id DESC"))
    return [dict(row) for row in result]