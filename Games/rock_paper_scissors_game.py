import tkinter as tk
from PIL import Image, ImageTk
import random

root = tk.Tk()
root.title("PIEDRA PAPEL O TIJERA")
root.geometry("800x600")


tk.Label(root, text="SELECCIONA PIEDRA PAPEL O TIJERA Y JUEGA !!!",
         font=("Arial", 18)
        ).grid(row=0, column=0, columnspan=3, pady=20)


result = tk.Label(root, text="", font=("Arial", 18))
result.grid(row=1, column=0, columnspan=3, pady=21)


score = tk.Label(root, text="Jugador: 0   |    Laptop: 0", font=("Arial", 16))
score.grid(row=2, column=0, columnspan=3, pady=10)


player_score = 0
laptop_score = 0

btn_restart = None
def reiniciar_juego():
    global player_score, laptop_score, btn_restart
    player_score = 0
    laptop_score = 0
    result.config(text="")
    score.config(text=f"Jugador: {player_score}     |     CPU: {laptop_score}")
    

    if btn_restart:
        btn_restart.grid_forget()
  
    btn_rock.config(state='normal')
    btn_paper.config(state='normal')
    btn_scissor.config(state='normal')

def mostrar_boton_reinicio():
    global btn_restart
    btn_restart = tk.Button(root, text="🔄 VOLVER A JUGAR", 
                           font=("Arial", 16, "bold"),
                           bg="#4CAF50", fg="white",
                           command=reiniciar_juego,
                           padx=20, pady=10)
    btn_restart.grid(row=4, column=0, columnspan=3, pady=30)


def verificar_ganador ():
    global btn_restart
    if player_score == 5:
        result.config (text='FELICIDADES GANAS LAS 5 PARTIDAS !!!!',bg="#CD7CF3")
        btn_rock.config(state='disabled')
        btn_paper.config(state='disabled')
        btn_scissor.config(state='disabled')
        mostrar_boton_reinicio()
        return True
    elif laptop_score== 5: 
        result.config (text='!LA COMPUTADORA GANÓ! !INTENTALO DE NUEVO!',bg="#CD7CF3")
        btn_rock.config(state='disabled')
        btn_paper.config(state='disabled')
        btn_scissor.config(state='disabled')
        mostrar_boton_reinicio()
        return False

def play(eleccion_jugador): 
    global player_score, laptop_score
    options = ['rock', 'paper', 'scissor']
    eleccion_laptop = random.choice(options)
    
    if eleccion_jugador == eleccion_laptop:
        mensaje = f'EMPATE'
    elif (eleccion_jugador == "rock" and eleccion_laptop == "scissor") or \
         (eleccion_jugador == "paper" and eleccion_laptop == "rock") or \
         (eleccion_jugador == "scissor" and eleccion_laptop == "paper"):
        player_score += 1
        mensaje = f"GANASTE"
    else:
        laptop_score += 1
        mensaje = f"PERDISTE"

    result.config(text=mensaje)
    score.config(text=f"Jugador: {player_score}     |     CPU: {laptop_score}")
    verificar_ganador()



img_rock = ImageTk.PhotoImage(Image.open("rock.jpg").resize((150, 150)))
img_paper = ImageTk.PhotoImage(Image.open("paper.png").resize((150, 150)))
img_scissor = ImageTk.PhotoImage(Image.open("scissor.png").resize((150, 150)))


btn_rock = tk.Button(root, image=img_rock, command=lambda: play("rock"))
btn_paper = tk.Button(root, image=img_paper, command=lambda: play("paper"))
btn_scissor = tk.Button(root, image=img_scissor, command=lambda: play("scissor"))

btn_rock.grid(row=3, column=0, padx=30, pady=40)
btn_paper.grid(row=3, column=1, padx=30, pady=40)
btn_scissor.grid(row=3, column=2, padx=30, pady=40)

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)

root.mainloop()