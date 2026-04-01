def exemplo_while_contagem(limite: int) -> list[int]:
    
    numeros: list[int] = []
    contador = 0 
    
    while contador <= limite:
        
        numeros.append(contador)
        contador += 1
    
    return numeros

print(exemplo_while_contagem(5))