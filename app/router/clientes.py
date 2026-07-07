from fastapi import APIRouter
from app.banco import conectar

router = APIRouter()


@router.get("/clientes")
def listar_clientes():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM clientes
    ORDER BY nome
    """)

    clientes = cursor.fetchall()

    conexao.close()

    return clientes