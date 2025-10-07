import serial
import tkinter as tk
port = 'COM9' #Configurar el puerto dependiendo de el equipo
baudrate = 9600
ser = serial.Serial(port, baudrate)
def encender_led():
    ser.write(b'a') #Enviar el comando para encender el led
    print("LED Encendido")
def apagar_led():
    ser.write(b'b') #Enviar el comando para apagar el led
    print("LED Apagado")
# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Control de LED")
boton_encender = tk.Button(ventana, text="Encender LED", command=encender_led)
boton_encender.pack(pady=10)
boton_apagar = tk.Button(ventana, text="Apagar LED", command=apagar_led)
boton_apagar.pack(pady=10)
#iniciar el bucle principal de la interfaz gráfica
ventana.mainloop()
# Cerrar el puerto serial al finalizar
ser.close()