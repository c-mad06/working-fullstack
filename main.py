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


@app.get("/")
def root():
    return {"message": "Introducing my Assignment"}

@app.get("/Driverinfo/")
def get_all_Driverinfo():
    cursor = conn.cursor()
    cursor.execute("SELECT Last_Name From DriverInfo")
    result = cursor.fetchall()
    return{"Driverinfo": result}

@app.get("/DriverInfo/{Drivers_License}", response_model=DriverInfo)
def read_item(Drivers_License: int):
    cursor = conn.cursor()
    query = "SELECT Drivers_License, Last_Name FROM DriverInfo WHERE Drivers_License=%s"
    cursor.execute(query, (Drivers_License,))
    item = cursor.fetchone()
    cursor.close()
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return {"Drivers_License": item[0], "Last_Name": item[1]}


