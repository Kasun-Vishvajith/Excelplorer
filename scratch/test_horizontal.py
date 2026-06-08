import sys
import msvcrt
from rich.console import Console

console = Console()

def prompt_horizontal_confirm(question_text):
    """
    Prompts the user with a horizontal Yes/No selector inline.
    Left/Right arrow keys toggle, Enter confirms.
    """
    # Yes = True, No = False
    selected = True
    
    # Hide terminal cursor if possible (standard ANSI escape)
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()
    
    try:
        while True:
            # Format the options based on current selection
            if selected:
                # Yes highlighted
                yes_opt = "[bold black bg:cyan] Yes [/]"
                no_opt = "[dim] No [/]"
            else:
                # No highlighted
                yes_opt = "[dim] Yes [/]"
                no_opt = "[bold black bg:cyan] No [/]"
                
            # Clear line and print inline
            sys.stdout.write("\r")
            # We print the question and the buttons
            console.print(f"[bold cyan]?[/bold cyan] [bold]{question_text}[/bold]  {yes_opt}  {no_opt}", end="", flush=True)
            
            # Read key press
            ch = msvcrt.getch()
            
            if ch == b'\r' or ch == b'\n':
                # Enter confirmed
                break
            elif ch == b'\xe0' or ch == b'\x00':
                # Special key (arrow keys)
                sub_ch = msvcrt.getch()
                if sub_ch == b'K': # Left arrow
                    selected = True
                elif sub_ch == b'M': # Right arrow
                    selected = False
            elif ch.lower() == b'y':
                selected = True
            elif ch.lower() == b'n':
                selected = False
            elif ch == b'\x03': # Ctrl+C
                sys.stdout.write("\033[?25h\n")
                sys.stdout.flush()
                raise KeyboardInterrupt
                
        # Print final state with normal colors and newline
        sys.stdout.write("\r")
        ans_str = "[cyan]Yes[/cyan]" if selected else "[cyan]No[/cyan]"
        console.print(f"[bold cyan]?[/bold cyan] [bold]{question_text}[/bold] {ans_str}")
        
    finally:
        # Restore terminal cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()
        
    return selected

if __name__ == "__main__":
    print("Testing custom inline horizontal prompt...")
    res = prompt_horizontal_confirm("Would you like to split the dataset?")
    print("Result:", res)
