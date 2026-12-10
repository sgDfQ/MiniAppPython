from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.erreurs import reponse
from app.routes import conversion, lot, math, texte, validation

app = FastAPI(title="Mini API")


@app.exception_handler(HTTPException)
async def gerer_erreur_http(request, exc):
    # 400 (erreur_400), 404 (route inconnue)... au format commun
    return JSONResponse(status_code=exc.status_code, content=reponse(erreur=exc.detail))


@app.exception_handler(RequestValidationError)
async def gerer_erreur_validation(request, exc):
    # 422 : paramètre du mauvais type ou corps JSON incomplet.
    # Message volontairement générique : le détail de FastAPI (exc.errors()) n'est pas renvoyé.
    return JSONResponse(status_code=422, content=reponse(erreur="Requête invalide"))


@app.get("/sante")
def sante():
    return reponse({"statut": "ok"})


app.include_router(math.router)
app.include_router(texte.router)
app.include_router(conversion.router)
app.include_router(validation.router)
app.include_router(lot.router)
