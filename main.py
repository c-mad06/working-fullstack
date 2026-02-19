from itertools import product
from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Optional
from dbConn import conn

app = FastAPI()
# Pydantic model to define the schema of the data for PUT, POST, & DELETE

class DriverInfo(BaseModel):
    Drivers_License: int
    Last_Name: str

class Violations(BaseModel):
    Violation_ID: int
    Officer_Name: str


class OfficerCreate(BaseModel):
    Officer_Name: str
    Personal_Number: int


@app.get("/")
async def root():
    return {"message": "Introducing my Assignment"}

@app.get("/Driverinfo/")
async def get_all_Driverinfo():
    cursor = conn.cursor()
    cursor.execute("SELECT Last_Name From DriverInfo")
    result = cursor.fetchall()
    cursor.close()
    return{"Driverinfo": result}

@app.get("/DriverInfo/{Drivers_License}", response_model=DriverInfo)
async def read_item(Drivers_License: int):
    cursor = conn.cursor()
    query = "SELECT Drivers_License, Last_Name FROM DriverInfo WHERE Drivers_License=%s"
    cursor.execute(query, (Drivers_License,))
    item = cursor.fetchone()
    cursor.close()
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return {"Drivers_License": item[0], "Last_Name": item[1]}

@app.get("/VoilationID/{Violation_ID}", response_model=Violations)
async def read_item(Violation_ID: int):
    cursor = conn.cursor()
    query = "SELECT Violation_ID, Officer_Name FROM Violations WHERE Violation_ID=%s"
    cursor.execute(query, (Violation_ID,))
    item = cursor.fetchone()
    cursor.close()
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return {"Violation_ID": item[0], "Officer_Name": item[1]}

@app.post("/OfficerInfo/", response_model=OfficerCreate)
def add_officer(officer: OfficerCreate):
    cursor = conn.cursor()
    query = "INSERT INTO OfficerInfo (Officer_Name, Personal_Number) VALUES (%s, %s)"
    
    cursor.execute(query, (officer.Officer_Name, officer.Personal_Number))
    conn.commit() 
    
    cursor.close()
    return officer


