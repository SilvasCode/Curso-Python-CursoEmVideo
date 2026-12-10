
from rich.console import Console
from rich.text import Text

console = Console()


class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        self.pagina_atual = 1

    def abrir(self):
        console.print(
            f"Você acabou de abrir o livro "
            f"[bold red]'{self.titulo}'[/bold red] "
            f"que tem [bold yellow]{self.paginas}[/bold yellow] "
            f"páginas no total."
        )
        console.print(
            f"Você agora está na página [bold yellow]{self.pagina_atual}[/bold yellow]"
        )

    def avancar_paginas(self, quantidade):

        if quantidade > 0 and self.pagina_atual + quantidade <= self.paginas:

            inicio = self.pagina_atual
            destino = inicio + quantidade

            sequencia = Text()

            for pagina in range(inicio + 1, destino + 1):
                sequencia.append(f"Pág{pagina}", style="white")

                if pagina < destino:
                    sequencia.append(" ▶ ", style="yellow")

            console.print(sequencia, end=" ")

            self.pagina_atual = destino

            console.print(
                f"[bold cyan]Você avançou {quantidade} páginas "
                f"e agora está na página "
                f"[bold yellow]{self.pagina_atual}[/bold yellow][/bold cyan]"
            )

        else:
            console.print(
                "[bold red]Não é possível avançar! "
                "Você ultrapassou o limite de páginas.[/bold red]"
            )


l1 = Livro(":open_book: [blue]10 coisas que aprendi[/]", 20)

l1.abrir()
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(50)
