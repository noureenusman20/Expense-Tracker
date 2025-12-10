from fastapi import FastAPI
from database import engine, Base
from endpoint import router as expense_router
import model

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(expense_router)
