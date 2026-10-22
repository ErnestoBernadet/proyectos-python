"""Es un juego que se basa en memorizar los numeros que te lanza el programa,
cuando fallas, te indica que reinicies el juego"""
#Ernesto_Bernadet
from tkinter import *
import random
vtn = Tk()
vtn.title("Juego de memoria")
vtn.geometry("350x300")
secuencia = []
entrada_usuario = []
# Mostrar secuencia
def mostrar():
    global secuencia, entrada_usuario
    entrada_usuario = []
    secuencia.append(random.randint(0, 9))
    resultado.set("Memoriza: " + " ".join(map(str, secuencia)))
# Verificar respuesta
def verificar():
    try:
        user = entrada.get().split()

        user = [int(x) for x in user]

        if user == secuencia:
            resultado.set("🎉 Correcto! siguiente nivel")
            mostrar()
        else:
            resultado.set("X Fallaste. Reiniciando")
            reiniciar()
    except:
        resultado.set("X Escribe números separados por espacio")
# Reiniciar juego
def reiniciar():
    global secuencia
    secuencia = []
    entrada.delete(0, END)
# Texto
Label(vtn, text="Juego de memoria", font=("Arial", 14)).pack(pady=10)
# Botón mostrar secuencia
Button(vtn, text="Mostrar secuencia", command=mostrar).pack(pady=5)
# Entrada del usuario
entrada = Entry(vtn, width=30)
entrada.pack(pady=5)
# Botón verificar
Button(vtn, text="Comprobar", command=verificar).pack(pady=5)
# Resultado
resultado = StringVar()
Label(vtn, textvariable=resultado).pack(pady=10)
# Botón reiniciar
Button(vtn, text="Reiniciar", command=reiniciar).pack(pady=5)
# Salir
Button(vtn, text="Salir", command=vtn.destroy).pack(pady=5)
vtn.mainloop()