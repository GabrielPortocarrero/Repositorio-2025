class Veterinario:
animais = []

class Animal:
 def init(sefl, nome, idade, peso, cor, raca):
sefl.nome = nome
sefl.idade = idade 
sefl.peso = peso 
sefl.cor = cor 
sefl.raca = raca 

def _str_(sefl):
    return (f"Nome: {sefl.nome} /idade: {sefl.idade} / Peso: {sefl.peso} /Cor: {sefl.cor} / Raça: {sefl.raca}")
r} Raça: {sefl.raca}")

class Coelho(Animal):
    pass

class Cobra(Animal):
    pass

class Peixe(Animal):
    pass