import os
import time
from rich.console import Console
from rich.live import Live
console = Console()
console.print(caracter,style="cyan", end="")
letra = """Every day and every night
I always dream that you are by my side
Oh baby, every day and every night
Well, I said everything's gonna be alright
And I'll fly with you
I'll fly with you
I'll fly with you
I'll fly with youuuuuuu
"""
#variable
lineas=letra.splitlines()

for linea_cancion in lineas:
    print(linea_cancion)
    time.sleep(2)