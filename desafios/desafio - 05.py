
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()


class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = []

    def add_favoritos(self, jogo):
        self.favoritos.append(jogo)

    def ficha(self):
        texto = Text()

        texto.append("Nome real: ", style="bold cyan")
        texto.append(f"{self.nome}\n\n")

        texto.append("Jogos favoritos:\n", style="bold yellow")

        for jogo in self.favoritos:
            texto.append(f"  🎮 {jogo}\n", style="green")

        painel = Panel(
            texto,
            title=f"[bold white]Jogador <{self.nick}>[/]",
            border_style="bright_blue",
            padding=(1, 2)
        )

        console.print(painel)


# Primeiro jogador
j1 = Gamer("Fabricio da Silva", "detonator2025")
j1.add_favoritos("Fortnite")
j1.add_favoritos("God of War")
j1.add_favoritos("Minecraft")

# Segundo jogador
j2 = Gamer("Olivia Souza", "peach_raivosa")
j2.add_favoritos("Mario Bros")
j2.add_favoritos("Call of Duty")
j2.add_favoritos("The Sims")

# Exibindo as fichas
j1.ficha()
j2.ficha()
