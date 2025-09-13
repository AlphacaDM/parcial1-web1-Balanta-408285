import tkinter as tk
from tkinter import messagebox
import random
import csv
from datetime import datetime

HISTORIAL_CSV = "historial_sensores.csv"

def simular_valores():
    humedad = round(random.uniform(30.0, 100.0), 2)
    temperatura = round(random.uniform(20.0, 60.0), 2)
    vibracion = round(random.uniform(1.0, 10.0), 2)
    gases = round(random.uniform(50, 300), 2)
    return humedad, temperatura, vibracion, gases

def guardar_en_historial(humedad, temp, vibracion, gases):
    tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORIAL_CSV, mode='a', newline='') as archivo:
        writer = csv.writer(archivo)
        writer.writerow([tiempo, humedad, temp, vibracion, gases])

def actualizar_valores():
    humedad, temp, vibracion, gases = simular_valores()

    lbl_humedad.config(text=f"{humedad} %")
    lbl_temp.config(text=f"{temp} °C")
    lbl_vibracion.config(text=f"{vibracion}")
    lbl_gases.config(text=f"{gases} ppm")

    guardar_en_historial(humedad, temp, vibracion, gases)

    alertas = []

    if humedad >= 80:
        alertas.append(f"Humedad crítica: {humedad}%")
        lbl_estado_humedad.config(text="CRÍTICO", fg="red")
    else:
        lbl_estado_humedad.config(text="Normal", fg="green")

    if temp >= 50:
        alertas.append(f"Temperatura elevada: {temp}°C")
        lbl_estado_temp.config(text="CRÍTICO", fg="red")
    else:
        lbl_estado_temp.config(text="Normal", fg="green")

    if vibracion >= 7.0:
        alertas.append(f"Vibración peligrosa: {vibracion}")
        lbl_estado_vibracion.config(text="CRÍTICO", fg="red")
    else:
        lbl_estado_vibracion.config(text="Normal", fg="green")

    if gases >= 200:
        alertas.append(f"Gases tóxicos detectados: {gases} ppm")
        lbl_estado_gases.config(text="CRÍTICO", fg="red")
    else:
        lbl_estado_gases.config(text="Normal", fg="green")

    if alertas:
        mensaje = "\n".join(alertas)
        messagebox.showwarning("¡ALERTA DE RIESGO!", mensaje)

    ventana.after(5000, actualizar_valores)

def inicializar_archivo():
    try:
        with open(HISTORIAL_CSV, 'x', newline='') as archivo:
            writer = csv.writer(archivo)
            writer.writerow(["Fecha y hora", "Humedad (%)", "Temperatura (°C)", "Vibración", "Gases (ppm)"])
    except FileExistsError:
        pass

ventana = tk.Tk()
ventana.title("Sistema de Monitoreo - Construcción")
ventana.geometry("500x400")
ventana.resizable(False, False)

tk.Label(ventana, text="SIMULADOR DE MONITOREO ESTRUCTURAL", font=("Arial", 14, "bold")).pack(pady=10)

frame = tk.Frame(ventana)
frame.pack()

def fila_sensor(nombre, unidad):
    tk.Label(frame, text=nombre, font=("Arial", 12)).pack()
    valor = tk.Label(frame, text="--", font=("Arial", 18))
    valor.pack()
    estado = tk.Label(frame, text="Sin datos", font=("Arial", 12))
    estado.pack(pady=(0, 10))
    return valor, estado

lbl_humedad, lbl_estado_humedad = fila_sensor("Humedad", "%")
lbl_temp, lbl_estado_temp = fila_sensor("Temperatura", "°C")
lbl_vibracion, lbl_estado_vibracion = fila_sensor("Vibración", "")
lbl_gases, lbl_estado_gases = fila_sensor("Gases", "ppm")

inicializar_archivo()
actualizar_valores()

ventana.mainloop()
