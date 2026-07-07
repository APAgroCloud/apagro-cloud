from email.mime import text
import sqlite3

def conectar():
    conexao = sqlite3.connect("database/apagro.db")
    return conexao

def criar_tabela():
    
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS usuarios(
                   
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   
                   usuario TEXT UNIQUE,
                   
                   senha TEXT,
                   
                   perfil TEXT
    
    )
    """)
    conexao.commit()

    conexao.close()

def inserir_usuario(usuario, senha, perfil):
   
    conexao = conectar()
    
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT INTO usuarios(usuario,senha,perfil)
                   
    VALUES(?,?,?)
    """, (usuario, senha, perfil))

    conexao.commit()
    conexao.close()

def criar_tabela_clientes():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS clientes (
                   
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   
                   nome TEXT NOT NULL,
                   
                   telefone TEXT,
                   
                   email TEXT,
                   
                   cidade TEXT,
                   
                   estado TEXT
                   
)
""")

    conexao.commit()
    conexao.close()

def criar_tabela_fazendas():

    cliente = int(input("ID do Cliente: "))

    nome = input("Nome da Fazenda: ")

    municipio = input("Município: ")

    estado = input("Estado: ")

    area = float(input("Área (ha): "))

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

        INSERT INTO fazendas

        (cliente_id,nome,municipio,estado,area)

        VALUES(?,?,?,?,?)

    """,(cliente,nome,municipio,estado,area))

    conexao.commit()

    conexao.close()

    print("Fazenda cadastrada.")

def cadastrar_fazenda():

    cliente = int(input("ID do Cliente: "))

    nome = input("Nome da Fazenda: ")

    municipio = input("Município: ")

    estado = input("Estado: ")

    area = float(input("Área (ha): "))

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

        INSERT INTO fazendas

        (cliente_id,nome,municipio,estado,area)

        VALUES(?,?,?,?,?)

    """,(cliente,nome,municipio,estado,area))

    conexao.commit()

    conexao.close()

    print("Fazenda cadastrada.")

def listar_fazendas():
    
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM fazendas")

    fazendas = cursor.fetchall()

    print("\n==== FAZENDAS ====")

    for fazenda in fazendas:
        print(fazenda)

    conexao.close()

def criar_tabela_talhoes():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS talhoes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fazenda_id INTEGER NOT NULL,

        nome TEXT NOT NULL,

        area REAL,

        cultura TEXT,

        safra TEXT,
                   
        geometria TEXT

        FOREIGN KEY(fazenda_id)
        REFERENCES fazendas(id)

    )

    """)
    conexao.commit()
    conexao.close()

def _ensure_talhoes_columns():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("PRAGMA table_info(talhoes)")
    colunas = [coluna[1] for coluna in cursor.fetchall()]

    if "safra" not in colunas:
        cursor.execute("ALTER TABLE talhoes ADD COLUMN safra TEXT")

    if "cultura" not in colunas:
        cursor.execute("ALTER TABLE talhoes ADD COLUMN cultura TEXT")
    if "arquivo_shp" not in colunas:
        cursor.execute("ALTER TABLE talhoes ADD COLUMN arquivo_shp TEXT")
    conexao.commit()
    conexao.close()


def atualizar_arquivo_shp(id_talhao, caminho):
    """Atualiza o campo arquivo_shp do talhão especificado."""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    UPDATE talhoes
    SET arquivo_shp = ?
    WHERE id = ?
    """, (caminho, id_talhao))

    conexao.commit()
    conexao.close()


# garantir colunas extras
_ensure_talhoes_columns()

def dashboard():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM clientes")
    clientes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM fazendas")
    fazendas = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM talhoes")
    talhoes = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(area) FROM talhoes")

    area = cursor.fetchone()[0]

    if area is None:
        area = 0

    conexao.close()

    return clientes, fazendas, talhoes, area