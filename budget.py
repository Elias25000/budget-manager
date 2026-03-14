from rich.console import Console
from rich.table import Table
from rich import box
from database import ajouter_transaction, get_transactions, get_solde

console = Console()

def afficher_transactions():
    transactions = get_transactions()
    
    table = Table(title="📊 Historique des transactions", box=box.ROUNDED)
    table.add_column("ID", style="dim")
    table.add_column("Type", style="bold")
    table.add_column("Catégorie")
    table.add_column("Montant", justify="right")
    table.add_column("Description")
    table.add_column("Date", style="dim")

    for t in transactions:
        couleur = "green" if t[1] == "revenu" else "red"
        signe = "+" if t[1] == "revenu" else "-"
        table.add_row(
            str(t[0]),
            f"[{couleur}]{t[1]}[/{couleur}]",
            t[2],
            f"[{couleur}]{signe}{t[3]}€[/{couleur}]",
            t[4],
            str(t[5])
        )
    
    console.print(table)

def afficher_solde():
    revenus, depenses, solde = get_solde()
    couleur = "green" if solde >= 0 else "red"
    
    table = Table(title="💰 Résumé du budget", box=box.ROUNDED)
    table.add_column("", style="bold")
    table.add_column("Montant", justify="right")
    
    table.add_row("Total revenus", f"[green]+{revenus}€[/green]")
    table.add_row("Total dépenses", f"[red]-{depenses}€[/red]")
    table.add_row("Solde", f"[{couleur}]{solde}€[/{couleur}]")
    
    console.print(table)

def ajouter_revenu():
    categorie = console.input("[bold green]Catégorie (salaire/freelance/autre) : [/bold green]")
    montant = float(console.input("[bold green]Montant (€) : [/bold green]"))
    description = console.input("[bold green]Description : [/bold green]")
    ajouter_transaction("revenu", categorie, montant, description)
    console.print("[bold green]✓ Revenu ajouté ![/bold green]")

def ajouter_depense():
    categorie = console.input("[bold red]Catégorie (nourriture/transport/loisirs/autre) : [/bold red]")
    montant = float(console.input("[bold red]Montant (€) : [/bold red]"))
    description = console.input("[bold red]Description : [/bold red]")
    ajouter_transaction("depense", categorie, montant, description)
    console.print("[bold red]✓ Dépense ajoutée ![/bold red]")
