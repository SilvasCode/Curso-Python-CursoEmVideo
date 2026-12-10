
from rich.console import Console
from rich.panel import Panel

console = Console()


class Churrasco:
    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.quant = quant

    def analisar(self):
        consumo = 400
        preco = 82.40

        carne = self.quant * (consumo / 1000)
        custo = carne * preco
        por_pessoa = custo / self.quant

        texto = (
            f"Analisando {self.titulo} com {self.quant} convidados\n"
            f"Cada participante comera {consumo / 1000}Kg e cada Kg custa R${preco:.2f}\n"
            f"Recomendo comprar {carne:.3f}Kg de carne\n"
            f"O custo total sera de R${custo:.2f}\n"
            f"Cada pessoa pagara R${por_pessoa:.2f} para participar."
        )

        painel = Panel(texto, title=self.titulo)
        console.print(painel)


c1 = Churrasco("Churras dos Amigos", 15)
c1.analisar()



