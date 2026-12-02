from fastapi import FastAPI


app = FastAPI(
title="Finance API"
)

@app.get("/")
def root():
    return {"message": "Finance API Running"}