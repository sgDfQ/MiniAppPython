from fastapi import FastAPI

from app.routes import conversion, math, texte, validation

app = FastAPI(title="Mini API")


@app.get("/sante")
def sante():
    return {"statut": "ok"}


app.include_router(math.router)
app.include_router(texte.router)
app.include_router(conversion.router)
app.include_router(validation.router)
