import geopandas as gpd
from banco import conectar

def importar_talhoes():

    caminho = input("Caminho do SHP: ")

    fazenda_id = int(input("ID da Fazenda: "))

    mapa = gpd.read_file(caminho)

    print(f"\nForam encontrados {len(mapa)} polígonos.")

    mapa["area_ha"] = mapa.geometry.area / 10000

conexao = conectar()

cursor = conexao.cursor()

for indice, linha in mapa.iterrows():

    nome = f"Talhão {indice+1}"

    area = linha["area_ha"]

    geometria = linha.geometry.wkt

    cursor.execute("""

    INSERT INTO talhoes

    (fazenda_id,nome,area,geometria)

    VALUES(?,?,?,?)

    """,(fazenda_id,nome,area,geometria))

conexao.commit()

conexao.close()