from rich.console import Console
from rich.panel import Panel
from database import init_db
from budget import afficher_transactions, afficher_solde, ajouter_revenu, ajouter_depense

console = Console()

def menu():
    console.print(Panel.fit(
        "[bold cyan]💰 Budget Manager[/bold cyan]\n"
        "[dim]Gérez vos revenus et dépenses facilement[/dim]",
    ))
    
    console.print("\n[bold]1.[/bold] Ajouter un revenu")
    console.print("[bold]2.[/bold] Ajouter une dépense")
    console.print("[bold]3.[/bold] Voir toutes les transactions")
    console.print("[bold]4.[/bold] Voir mon solde")
    console.print("[bold]5.[/bold] Quitter\n")

def main():
    init_db()
    
    while True:
        menu()
        choix = console.input("[bold yellow]Votre choix : [/bold yellow]")
        
        if choix == "1":
            ajouter_revenu()
        elif choix == "2":
            ajouter_depense()
        elif choix == "3":
            afficher_transactions()
        elif choix == "4":
            afficher_solde()
        elif choix == "5":
            console.print("[bold]Au revoir ![/bold]")
            break
        else:
            console.print("[red]Choix invalide, réessayez.[/red]")

if __name__ == "__main__":
    main()

