import customtkinter as ctk
ventana = ctk.CTk()
ventana.title("Calculadora v0.1")
ventana.geometry("550x250")
ventana.maxsize(550, 250)
ventana.minsize(550, 250)
ventana.configure(fg_color="#1e1e1e")

entrada1 = ctk.CTkEntry(ventana, font=("Segoe UI", 16), width=190) 
entrada1.place(x=100, y=10)

entrada2 = ctk.CTkEntry(ventana, font=("Segoe UI", 16), width=190)
entrada2.place(x=100, y=50)

resultado = ctk.CTkLabel(ventana, text="Resultado:", font=("Segoe UI", 16, "bold"))
resultado.place(x=320, y=30)

def sumar():
    num1 = float(entrada1.get())
    num2 = float(entrada2.get())
    suma = num1 + num2
    resultado.configure(text="Resultado: " + str(suma))

boton_sumar = ctk.CTkButton(ventana, text="+", command=sumar, font=("Segoe UI", 16), width=40, height=40)
boton_sumar.place(x=100, y=90)

def resta():
    num1 = float(entrada1.get())
    num2 = float(entrada2.get())
    resta = num1 - num2
    resultado.configure(text="Resultado: " + str(resta))

boton_restar = ctk.CTkButton(ventana, text="-", command=resta, font=("Segoe UI", 16), width=40, height=40)
boton_restar.place(x=150, y=90)

def multiplicar():
    num1 = float(entrada1.get())
    num2 = float(entrada2.get())
    multiplicar = num1 * num2
    resultado.configure(text="Resultado: " + str(multiplicar))

boton_multiplicar = ctk.CTkButton(ventana, text="×", command=multiplicar, font=("Segoe UI", 16), width=40, height=40)
boton_multiplicar.place(x=200, y=90)

def dividir():
    num1 = float(entrada1.get())
    num2 = float(entrada2.get())
    dividir = num1 / num2
    resultado.configure(text="Resultado: " + str(dividir))

boton_dividir = ctk.CTkButton(ventana, text="÷", command=dividir, font=("Segoe UI", 16), width=40, height=40)
boton_dividir.place(x=250, y=90)

def limpiar():
    entrada1.delete(0, "end")
    entrada2.delete(0, "end")
    resultado.configure(text="Resultado:")

boton_limpiar = ctk.CTkButton(ventana, text="C", command=limpiar, font=("Segoe UI", 16, "bold"),width=40, height=40)
boton_limpiar.place(x=100, y=140)

ventana.mainloop()

