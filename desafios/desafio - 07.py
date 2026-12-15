from rich.console import Console
from rich.panel import Panel
from rich import box

console = Console()


# CLASSE CONTROLE REMOTO
class ControleRemoto:

    def __init__(self):
        self.ligada = False
        self.canal = 1
        self.volume = 5

    def ligar_desligar(self):
        self.ligada = not self.ligada

        if self.ligada:
            console.print("[bold green]TV ligada com sucesso![/bold green]")
        else:
            console.print("[bold red]TV desligada![/bold red]")

    def mudar_canal(self, canal):
        if not self.ligada:
            console.print("[red]Ligue a TV primeiro![/red]")
            return

        if 1 <= canal <= 5:
            self.canal = canal
            console.print(f"[green]Canal alterado para {canal}![/green]")
        else:
            console.print("[bold red]Canal inválido! Escolha de 1 a 5.[/bold red]")

    def aumentar_volume(self):
        if not self.ligada:
            console.print("[red]Ligue a TV primeiro![/red]")
            return

        if self.volume < 10:
            self.volume += 1
            console.print(f"[green]Volume aumentado: {self.volume}/10[/green]")
        else:
            console.print("[yellow]Volume máximo atingido![/yellow]")

    def diminuir_volume(self):
        if not self.ligada:
            console.print("[red]Ligue a TV primeiro![/red]")
            return

        if self.volume > 0:
            self.volume -= 1
            console.print(f"[green]Volume diminuído: {self.volume}/10[/green]")
        else:
            console.print("[yellow]Volume mínimo atingido![/yellow]")

    def mostrar(self):

        if self.ligada:
            estado = "[bold green]● LIGADA[/bold green]"
            canal = f"[cyan]{self.canal}[/cyan]"
            volume = f"[yellow]{self.volume}/10[/yellow]"

            barra = (
                "[green]" + "█" * self.volume + "[/green]"
                + "[dim]" + "░" * (10 - self.volume) + "[/dim]"
            )
        else:
            estado = "[bold red]● DESLIGADA[/bold red]"
            canal = "[dim]---[/dim]"
            volume = "[dim]---[/dim]"
            barra = "[dim]TV desligada[/dim]"

        console.print(
            Panel(
                f"Estado: {estado}\n\n"
                f"Canal:  {canal}\n\n"
                f"Volume: {volume}  {barra}",
                title="[bold white]📺 TELEVISÃO[/bold white]",
                border_style="cyan",
                box=box.DOUBLE,
                padding=(1, 3),
                width=55
            )
        )


# PROGRAMA PRINCIPAL
tv = ControleRemoto()

while True:

    console.clear()

    tv.mostrar()

    console.print(
        Panel(
            "[bold cyan]1[/bold cyan] - Ligar / Desligar\n"
            "[bold cyan]2[/bold cyan] - Mudar canal\n"
            "[bold cyan]3[/bold cyan] - Aumentar volume\n"
            "[bold cyan]4[/bold cyan] - Diminuir volume\n"
            "[bold red]0[/bold red] - Sair",
            title="[bold yellow]CONTROLE REMOTO[/bold yellow]",
            border_style="yellow",
            box=box.ROUNDED,
            padding=(1, 3),
            width=55
        )
    )

    opcao = console.input("\n[bold white]Escolha uma opção: [/bold white]")

    if opcao == "1":
        tv.ligar_desligar()

    elif opcao == "2":
        try:
            canal = int(
                console.input("[cyan]Digite o canal (1 a 5): [/cyan]")
            )
            tv.mudar_canal(canal)

        except ValueError:
            console.print("[bold red]Digite um número válido![/bold red]")

    elif opcao == "3":
        tv.aumentar_volume()

    elif opcao == "4":
        tv.diminuir_volume()

    elif opcao == "0":
        console.print("[bold yellow]Programa encerrado![/bold yellow]")
        break

    else:
        console.print("[bold red]Opção inválida![/bold red]")

    if opcao != "0":
        console.input("\n[dim]Pressione ENTER para continuar...[/dim]")


