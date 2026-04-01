def conectar_banco(tentativas_maximas: int =3) -> bool:
    tentativa_atual = 1
    conectado = False
    
    while tentativa_atual <= tentativas_maximas and not conectado:
        print(f"Tentativa {tentativa_atual} de conexão...")
        
        conectado = simular_conexao()
    
    if not conectado:
        tentativa_atual += 1
    return conectado