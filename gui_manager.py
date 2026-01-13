import tkinter as tk

def crear_ventana():
    """Crea la ventana principal con robot y devuelve los widgets principales."""
    ventana = tk.Tk()
    ventana.title("Robot controlado por voz")
    ventana.geometry("500x500")
    ventana.config(bg="#1e1e1e")

    # Título de la ventana
    titulo = tk.Label(ventana, text="CONTROL POR VOZ - ROBOT INDUSTRIAL 4.0",
                      font=("Arial", 16, "bold"), bg="#1e1e1e", fg="#00ffcc")
    titulo.pack(pady=10)

    # Canvas donde se dibujarán los sensores del robot
    canvas = tk.Canvas(ventana, width=400, height=150, bg="#111", highlightthickness=0)
    canvas.pack(pady=20)

   # Crear sensores (óvalos) apagados inicialmente (grey20)
    temp   = canvas.create_oval(25, 30, 125, 130, fill="grey20")
    prox  = canvas.create_oval(145, 30, 245, 130, fill="grey20")
    energia = canvas.create_oval(265, 30, 365, 130, fill="grey20")


    # Label de instrucciones
    texto_label = tk.Label(ventana, text="Pulsa 'Escuchar' y da un comando. 🎤",
                           font=("Arial", 12), bg="#1e1e1e", fg="white")
    texto_label.pack(pady=10)

    # Label para mostrar resultados de reconocimiento
    resultado_label = tk.Label(ventana, text="...", font=("Arial", 14, "bold"),
                               bg="#1e1e1e", fg="#00ffcc")
    resultado_label.pack(pady=10)

    # Devolvemos todos los widgets necesarios
    return ventana, canvas, temp, prox, energia, texto_label, resultado_label