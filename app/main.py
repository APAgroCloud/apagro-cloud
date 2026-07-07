from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Form
from fastapi.responses import RedirectResponse
import sqlite3
from app.banco import conectar, dashboard
from app.router.clientes import router as clientes_router

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def inicio(request: Request):

    clientes, fazendas, talhoes, area = dashboard()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "clientes": clientes,
            "fazendas": fazendas,
            "talhoes": talhoes,
            "area": area
        }
    )



@app.get("/clientes", response_class=HTMLResponse)
def clientes(request: Request):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT *
        FROM clientes
        ORDER BY nome
    """)

    clientes = cursor.fetchall()

    conexao.close()

    return templates.TemplateResponse(
        request=request,
        name="clientes.html",
        context={
            "request": request,
            "clientes": clientes
        }
    )

@app.get("/novo_cliente")
def novo_cliente(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="novo_cliente.html",
        context={"request": request}
    )

@app.post("/salvar_cliente")
def salvar_cliente(

    nome: str = Form(...),

    telefone: str = Form(...),

    email: str = Form(...),

    cidade: str = Form(...),

    estado: str = Form(...)

):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

    INSERT INTO clientes

    (nome,telefone,email,cidade,estado)

    VALUES(?,?,?,?,?)

    """,(nome,telefone,email,cidade,estado))

    conexao.commit()

    conexao.close()

    return RedirectResponse(

        url="/clientes",

        status_code=303

    )

@app.get("/mapa")
def mapa(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="mapa.html",
        context={
            "request": request
        }
    )

app.include_router(clientes_router)