from banco import conectar

def cadastrar_clientes():

    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    cidade = input("Cidade: ")
    estado = input("Estado: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
                   INSERT INTO clientes
                   (nome, telefone, email, cidade, estado)
                   
                   VALUES (?,?,?,?,?)
                   """, (nome, telefone, email, cidade, estado))
    
    conexao.commit()
    conexao.close()

    print("\n✅Cliente cadastrado com sucesso!\n")

def listar_clientes():

    conexao = conectar()
    cursor = conexao.cursor()

    clientes = cursor.fetchall()

    print("\n==== CLIENTES ====")

    for clientes in clientes:
        print(cliente)

        conexao.close()
