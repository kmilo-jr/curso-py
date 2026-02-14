frutas= ["maçã", "banana", "laranja"]
print(frutas[0]) # imprime "maçã"
print(frutas[1]) # imprime "banana"
print(frutas[2]) # imprime "laranja"

print(frutas[-1]) # imprime "laranja"
print(frutas[-2]) # imprime "banana"
print(frutas[-3]) # imprime "maçã"

ponto = (3, 4)

print(ponto[0]) # imprime 3
print(ponto[1]) # imprime 4


minha_tupla = (1, 2, 3, 2, 4, 2)

print (minha_tupla.index(2)) # saída: 1
print (minha_tupla.index(2, 2)) #saída: 3
print (minha_tupla.index(2, 2, 4)) #saída: 3


pessoa={"nome"}:"João", "idade":25, "cidade": "Madri"}

print(pessoa["nome"]) # imprime "João"
print(pessoa["idade"]) # imprime 25
print(pessoa["cidade"]) # imprime "Madri"


pessoa = {"nome": "João", "idade": 25, "cidade": "Madri"}


print(pessoa.keys())    # Imprime dict_keys(["nome", "idade", "cidade"])
print(pessoa.values())  # Imprime dict_values(["João", 25, "Madri"])
print(pessoa.items())   # Imprime dict_items([("nome", "João"), ("idade", 25), ("cidade", "Madri")])


pessoa.update({"profissao": "Engenheiro"})
print(pessoa)  # Imprime {"nome": "João", "idade": 25, "cidade": "Madri", "profissao": "Engenheiro"}

frutas = ["maçã", "banana", "laranja"]


frutas.append("pera")
print(frutas)  # Imprime ["maçã", "banana", "laranja", "pera"]


frutas.insert(1, "uva")
print(frutas)  # Imprime ["maçã", "uva", "banana", "laranja", "pera"]


frutas.remove("banana")
print(frutas)  # Imprime ["maçã", "uva", "laranja", "pera"]


fruta_removida = frutas.pop(2)
print(frutas)  # Imprime ["maçã", "uva", "pera"]
print(fruta_removida)  # Imprime "laranja"


frutas.sort()
print(frutas)  # Imprime ["maçã", "pera", "uva"]


frutas.reverse()
print(frutas)  # Imprime ["uva", "pera", "maçã"]


nova_lista = [expressão for elemento in sequência if condição]

números = [1, 2, 3, 4, 5]
quadrados = [x ** 2 for x in números if x % 2 == 0]
print(quadrados)  # Imprime [4, 16]

ponto = (3, 4)

print(ponto[0])  # Imprime 3

print(ponto[1])  # Imprime 4-