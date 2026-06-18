from fastapi import FastAPI
from app.database import engine, Base
from app.routers import transactions, analytics

# Create the SQLite database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Enterprise Transaction API",
    description="Validates transactions, detects fraud using Advanced SQL, and provides Pandas analytics.",
    version="1.0.0"
)

# Wire up the routers
app.include_router(transactions.router)
app.include_router(analytics.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Enterprise Transaction API. Go to /docs for Swagger UI."}