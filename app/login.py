from usuarios import usuarios
def fazer_login():
    print("\n=== LOGIN ===")

    usuario = input("Usuário: ")
    senha = input("senha: ")
    if usuario in usuarios:
        if usuarios[usuario]["senha"] == senha:
            print("\n✅ Login realizado com sucesso!")
            print(f"Bem-vindo, {usuario}")
            print(f"Perfil: {usuarios[usuario]['perfil']}")
            return True
        
    print("\n❌ Usuário ou senha inválidos.")
    return False