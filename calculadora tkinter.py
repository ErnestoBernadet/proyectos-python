from tkinter import * 
vtn = Tk()
vtn.title("calculadora")
vtn.geometry("235x150")
vtn.configure(background='black')
resultado = StringVar()
#suma
def suma():
    suma= int(txt1.get())+int(txt2.get())
    return resultado.set(suma)
#resta
def resta():
    resta= int(txt1.get())-int(txt2.get())
    return resultado.set(resta)
#multiplicacion
def multi():
    multi= int(txt1.get())*int(txt2.get())
    return resultado.set(multi)
#division
def divi():
    if int(txt2.get()) == 0:
        resultado.set("No puedes dividir con o")
    else:
        res = int(txt1.get()) / int(txt2.get())
        resultado.set(res)
#cerrar la aplicacion
def cerrar():
    vtn.destroy()

lbl1 = Label(vtn,text="primer numero",bg='black',fg='white')
lbl1.grid(row=1,column=1)
txt1=Entry(vtn)
txt1.grid(row=1,column=2)

lbl2 = Label(vtn,text="segundo numero",bg='black',fg='white')
lbl2.grid(row=2, column=1)
txt2=Entry(vtn)
txt2.grid(row=2,column=2)

#boton de suma
btnsuma= Button(vtn,text="+",bg='yellow', fg='black', width=11,command=suma)
btnsuma.grid(row=3,column=1)
#boton de resta
btnresta= Button(vtn,text="-",bg='yellow', fg='black', width=11,command=resta)
btnresta.grid(row=3,column=2)
#boton de multiplicacion
btnmulti= Button(vtn,text="x",bg='yellow', fg='black', width=11,command=multi)
btnmulti.grid(row=4,column=1)
#boton de division
btndivi= Button(vtn,text="/",bg='yellow', fg='black', width=11,command=divi)
btndivi.grid(row=4,column=2)

#boton de cerrar la calculadora
btncerrar= Button(vtn,text="cerrar",bg='red',fg='white',width=30,command=cerrar)
btncerrar.grid(row=5,column=1,columnspan=2)

lblres= Label(vtn,bg='white',width=30,textvariable=resultado)
lblres.grid(row=6,column=1,columnspan=2)
vtn.mainloop()