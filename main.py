from supabase_cliente import criar_cliente, listar_clientes



from zapi_client import enviar_mensagem

''' Exemplo de uso 
criar_cliente(
    "Anderson",
    ""
    print("Cliente cadastrado!")

)'''




clientes = listar_clientes()

print(clientes)


for cliente in clientes:
    print("enviando mensagens")

    telefone = cliente["telefone"]
    nome = cliente["nome"]

    resultado = enviar_mensagem(
        telefone,
        f"Olá {nome}, mensagem enviada via Python + Supabase + Z-API!"
    )

    print(resultado)