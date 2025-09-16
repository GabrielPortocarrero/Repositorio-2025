class Animal:
def __init__(self, nome, idade ):
    self.nome = nome
    self.idade = idade 

def emitir_som(sefl):
    pass
def mover(self):
    pass
def alimentar(sefl):
    pass
def dormir(sefl):
    pass
def brincar(sefl):
    pass
def interagir(sefl, outro_animal):        
    pass
def exibir_informacoes(sefl):
    print(f"Nome: {sefl.nome}, Idade: {sefl.idade} anos")
def get_nome(sefl):
    return sefl.nome
def get_idade(sefl):
    return sefl.idade
def set_nome(sefl, nome):
    sefl.nome = nome
def set_idade(sefl, idade):
    sefl.idade = idade 
                                    
class Cachorro(Animal
def emitir_som(sefl):
    return "Latido"
def mover(sefl):
    return "Corre"
def alimentar(sefl):
    return "Come ração"
def dormir(sefl):
    return "Dorme no canil"
def brincar(sefl):
    return "Busca a bola"
def interagir(sefl, outro_animal):
    return f"{sefl.nome} abana o roborto para {outro_animal.nome}"
def exibir_informacoes(sefl):
    print(f"Cachorro - Nome: {sefl.nome}, Idade: {sefl.idade} anos")
    super().exibir_informacoes()
    print(f"Som: {sefl.emitir_som}")
    print(f"Mover: {sefl.mover}")                    
