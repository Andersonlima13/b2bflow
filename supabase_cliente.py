from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)


def criar_cliente(nome, telefone):
    response = (
        supabase
        .table("clientes")
        .insert({
            "nome": nome,
            "telefone": telefone
        })
        .execute()
    )

    return response.data


def listar_clientes():
    response = (
        supabase
        .table("clientes")
        .select("*")
        .execute()
    )

    return response.data