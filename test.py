import ollama
from myown_cli_template import console, show_banner, ModernMenu

# Affiche la bannière au démarrage
show_banner("TARDIS LLM", "Interface Llama 3.2")

console.print("[dim italic]Tapez 'quit' pour quitter la conversation.[/dim italic]\n")

while True:
    try:
        # Saisie stylisée (cyan pour l'utilisateur)
        user_input = console.input("[bold cyan]Vous[/bold cyan] > ")
        
        if user_input.lower() in ["quit", "exit"]:
            console.print("[yellow]Fermeture du lien neuronal...[/yellow]")
            break
        
        console.print("[bold magenta]Llama[/bold magenta] > ", end="")
        
        # Appel à Ollama
        stream = ollama.chat(
            model='llama3.2',
            messages=[{'role': 'user', 'content': user_input}],
            stream=True,
        )
        
        # Streaming avec affichage direct
        for chunk in stream:
            content = chunk['message']['content']
            console.print(content, end="")
        
        console.print() # Saut de ligne à la fin
        console.print() # Espace supplémentaire
        
    except KeyboardInterrupt:
        console.print("\n[yellow]Au revoir![/yellow]")
        break
    except Exception as e:
        console.print(f"\n[red]Erreur: {e}[/red]")
