from banco import conectar

def cadastrar_fazenda():

    conexao = conectar()
    cursor = conexao.cursor()

    print("\n=== CLIENTES CADASTRADOS ===")

    cursor.execute("SELECT id, nome FROM clientes")

    clientes = cursor.fetchall()

    for cliente in clientes:
        print(f"{cliente[0]} - {cliente[1]}")

    cliente_id = int(input("\nEscolha o ID do cliente: "))

    nome = input("Nome da Fazenda: ")
    municipio = input("Município: ")
    estado = input("Estado: ")
    area = float(input("Área (ha): "))

    cursor.execute("""

        INSERT INTO fazendas

        (cliente_id,nome,municipio,estado,area)

        VALUES(?,?,?,?,?)

    """,(cliente_id,nome,municipio,estado,area))

    conexao.commit()

    print("\nFazenda cadastrada com sucesso!")

    conexao.close()

def listar_fazendas():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

    SELECT
        fazendas.id,
        clientes.nome,
        fazendas.nome,
        fazendas.area

    FROM fazendas

    INNER JOIN clientes

    ON clientes.id = fazendas.cliente_id

    """)

    fazendas = cursor.fetchall()

    print("\n===== FAZENDAS =====")

    for fazenda in fazendas:

        print(f"""
ID: {fazenda[0]}
Cliente: {fazenda[1]}
Fazenda: {fazenda[2]}
Área: {fazenda[3]} ha
----------------------------
""")

    conexao.close()