from abc import ABC, abstractmethod #misturar()é um metodo

# Classe Mãe/Abstrata
class BebidaQuente(ABC): 

    def preparar(self): # metodo concreto
        print("==== Inicializando o Preparo ====")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("==== Bebida Pronta ====\n")

    def ferver_agua(self): # metodo concreto
        print("1. Fervendo a água a 100 graus Celsius.")


    @abstractmethod
    def misturar(self): # metodo abstrato - Obrigatório
        pass


    @abstractmethod
    def servir(self): # metodo abstrato - Obrigatório
        pass


# Subclasse/Filha
class Cafe(BebidaQuente):
    def misturar(self):
        print("2. Passando água pressurizada pelo pó de café moído.")

    def servir(self):
        print("3. Servindo em xícara pequena.")


# Subclasse/Filha
class Cha(BebidaQuente):
    def misturar(self):
        print("2. Mergulhando o sache de ervas na água. ")

    def servir(self):
        print("3. Servindo na caneca de porcelana com limão. ")


# Subclasse/Filha
class Leite(BebidaQuente):
    def misturar(self):
        print("2. Passando vapor pressurizada pelo bico do leite.")

    def servir(self):
        print("3. Servindo na caneca grande, já com café.")

