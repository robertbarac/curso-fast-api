from datetime import datetime
import zoneinfo
from fastapi import FastAPI, HTTPException, status
from models import Transaction, Invoice
from db import create_all_tables, SessionDep
from sqlmodel import select
from .routers import customers, transactions, invoices

app = FastAPI(lifespan=create_all_tables)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)

country_timezones = {
    "CO": "America/Bogota",
    "PE": "America/Lima",
    "BR": "America/Sao_Paulo",
    "MX": "America/Mexico_City",
    "AR": "America/Buenos_Aires"
}

# hola mundo
@app.get("/")
async def root():
    return {"Mensaje":"Hola mundo"}

# endpoint dinámico para mostrar hora
@app.get("/hora_actual/{iso_code}")
async def fechahora(iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone_str)
    hora = datetime.now(tz).strftime("%d/%m/%Y, %H:%M:%S")

    return {"Mensaje": f"Fecha y hora: {hora}"}