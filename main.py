from modules.gui_manager import crear_ventana
from modules.audio_manager import escuchar
from modules.command_processor import procesar_comando
from modules.security_manager import verificar_hablante # Importante
import tkinter as tk

def main():
    ventana, canvas, temp, prox, energia, texto_label, resultado_label = crear_ventana()
    
    # Añadimos un label extra para el estado de seguridad
    estado_seg_label = tk.Label(ventana, text="Seguridad: Bloqueado 🔒", bg="#1e1e1e", fg="orange")
    estado_seg_label.pack()

    def ejecutar_reconocimiento():
        texto_label.config(text="Escuchando... Habla ahora 🎧")
        ventana.update()
        
        text = escuchar()
        texto_label.config(text=f"Interpretado: {text if text else '...'}")
        
        # PASO DE SEGURIDAD: Verificamos si la frase contiene la clave
        es_usuario_valido = verificar_hablante(text)
        
        # Procesamos el comando pasando el resultado de la seguridad
        procesar_comando(text, canvas, (temp, prox, energia), 
                         resultado_label, estado_seg_label, ventana, es_usuario_valido)

    boton = tk.Button(ventana, text="Escuchar 🎤", command=ejecutar_reconocimiento,
                      font=("Arial", 14), bg="#00ffcc", fg="black", width=15)
    boton.pack(pady=20)
    ventana.mainloop()

if __name__ == "__main__":
    main()
