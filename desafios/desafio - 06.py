from rich import print


class Caneta:
    def __init__(self, cor):
        self.cor = cor
        self.tampada = True

    def destampar(self):
        if self.tampada == True:
            self.tampada = False
            print("[green]A caneta foi destampada![/green]")
        else:
            print("[yellow]A caneta já está destampada![/yellow]")

    def tampar(self):
        if self.tampada == False:
            self.tampada = True
            print("[red]A caneta foi tampada![/red]")
        else:
            print("[yellow]A caneta já está tampada![/yellow]")

    def escrever(self, texto):
        if self.tampada == True:
            print("[red]A caneta está tampada![/red]")
        else:
            print(f"[{self.cor}]{texto}[/{self.cor}]")

    def quebrar_linha(self, quantidade):
        print("\n" * quantidade)


# Criando as canetas 
c1 = Caneta("blue")
c2 = Caneta("dark_orange")
c3 = Caneta("green")

# Destampando as canetas
c1.destampar()
c2.destampar()
c3.destampar()

# Escrevendo
c1.escrever("Olá, tudo bem?")
c1.quebrar_linha(2)

c2.escrever("Olá, Gafanhoto!")
c3.escrever("Vamos exercitar!")
