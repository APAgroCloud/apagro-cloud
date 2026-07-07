from banco import conectar

def cadastrar_talhao():

    conexao = conectar()

    cursor = conexao.cursor()

    print("\n=== FAZENDAS ===")

    cursor.execute("""

    SELECT
        fazendas.id,
        clientes.nome,
        fazendas.nome

    FROM fazendas

    INNER JOIN clientes

    ON clientes.id = fazendas.cliente_id

    """)

    fazendas = cursor.fetchall()

    for fazenda in fazendas:

        print(
            f"{fazenda[0]} - {fazenda[1]} - {fazenda[2]}"
        )

    fazenda_id = int(input("\nEscolha a fazenda: "))

    nome = input("Nome do Talhão: ")

    area = float(input("Área (ha): "))

    cultura = input("Cultura: ")

    safra = input("Safra: ")

    arquivo_shp = input("Caminho do arquivo .shp: ")

    cursor.execute("""

    INSERT INTO talhoes

    (fazenda_id,nome,area,cultura,safra)

    VALUES(?,?,?,?,?)

    """,(fazenda_id,nome,area,cultura,safra))

    conexao.commit()

    conexao.close()

    print("\nTalhão cadastrado com sucesso!")

def listar_talhoes():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

    SELECT

        clientes.nome,

        fazendas.nome,

        talhoes.nome,

        talhoes.area,

        talhoes.cultura,

        talhoes.safra

    FROM talhoes

    INNER JOIN fazendas

        ON fazendas.id = talhoes.fazenda_id

    INNER JOIN clientes

        ON clientes.id = fazendas.cliente_id

    """)

    dados = cursor.fetchall()

    print("\n===== TALHÕES =====")

    for d in dados:

        print(f"""

Cliente : {d[0]}

Fazenda : {d[1]}

Talhão : {d[2]}

Área : {d[3]} ha

Cultura : {d[4]}

Safra : {d[5]}

-------------------------

""")

    conexao.close()
