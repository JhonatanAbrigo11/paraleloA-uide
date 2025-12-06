import tkinter as tk
from PIL import Image,ImageTk

root = tk.Tk()
root.title("PIEDRA PAPEL O TIJERA")
root.geometry("800x800")

tk.Label(root, text="SELECCIONA PIEDRA PAPEL O TIJERA Y JUEGA !!!",
         font=("Arial", 18)
        ).grid(row=0, column=0, columnspan=3, pady=20)


def click_piedra():
    print("Hiciste click en PIEDRA")

def click_papel():
    print("Hiciste click en PAPEL")

def click_tijera():
    print("Hiciste click en TIJERA")

img_rock = ImageTk.PhotoImage(Image.open("rock.jpg").resize((150,150)))
img_paper = ImageTk.PhotoImage(Image.open("paper.png").resize((150,150)))
img_scissor= ImageTk.PhotoImage(Image.open("scissor.png").resize((150,150)))

btn_rock = tk.Button(root, image=img_rock, command=click_piedra)
btn_paper = tk.Button(root, image=img_paper, command=click_papel)
btn_scissor = tk.Button(root, image=img_scissor, command=click_tijera)

btn_rock.grid(row=1, column=0, padx=30, pady=40)
btn_paper.grid(row=1, column=1, padx=30, pady=40 )
btn_scissor.grid(row=1, column=2, padx=30, pady=40)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)

"""
    Falta por realizar:
    1. Agregar Lógica de programación
    2. Mostrar resultado en pantalla
    3. Añadir puntaje
"""
root.mainloop()
