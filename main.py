import numpy as np
import cv2 as cv
import os
import tkinter as tk
from tkinter import filedialog, messagebox

def procesar_video(ruta_video):
    cap = cv.VideoCapture(ruta_video)

    if not cap.isOpened():
        messagebox.showerror("Error", "No se pudo abrir el video.")
        return

    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv.CAP_PROP_FPS) or 30.0

    out = cv.VideoWriter('output.mp4', cv.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

    hog = cv.HOGDescriptor()
    hog.setSVMDetector(cv.HOGDescriptor_getDefaultPeopleDetector())

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            break

        rects, _ = hog.detectMultiScale(frame, winStride=(8, 8), padding=(8, 8), scale=1.05)
        num_personas = len(rects)

        for (x, y, w, h) in rects:
            cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv.putText(frame, f'Personas detectadas: {num_personas}', (10, 30),
                   cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        out.write(frame)
        cv.imshow('Detección de Personas', frame)

        if cv.waitKey(1) & 0xFF == ord('s'):
            break

    cap.release()
    out.release()
    cv.destroyAllWindows()
    messagebox.showinfo("Proceso completado", "El video procesado se ha guardado como 'output.mp4'.")

def seleccionar_video():
    ruta = filedialog.askopenfilename(title="Selecciona un archivo de video",
                                      filetypes=[("Videos", "*.mp4 *.avi *.mov *.mkv *.webm")])
    if ruta:
        etiqueta_ruta.config(text=f"📁 Archivo seleccionado:\n{ruta}")
        ventana.update()
        procesar_video(ruta)

ventana = tk.Tk()
ventana.title("Detección de Personas en Video")
ventana.geometry("600x250")

etiqueta = tk.Label(ventana, text="Selecciona un video para procesar", font=("Arial", 14))
etiqueta.pack(pady=15)

boton = tk.Button(ventana, text="Subir video", font=("Arial", 12), command=seleccionar_video)
boton.pack(pady=5)

etiqueta_ruta = tk.Label(ventana, text="", font=("Arial", 10), wraplength=580, justify="center", fg="gray")
etiqueta_ruta.pack(pady=10)

ventana.mainloop()
