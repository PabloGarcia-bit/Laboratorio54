# Variable global para mantener el estado de la sesión
autenticado = False

def procesar_comando(text, canvas, sensores, resultado_label, estado_label, ventana, es_seguro=False):
    global autenticado
    temp, prox, energia = sensores
    text = text.lower()

    # --- 1. LÓGICA DE DESBLOQUEO AUTOMÁTICO ---
    # Si detecta tu identidad, se desbloquea y ENCIENDE el semáforo de inmediato
    if "pablo" in text or "autoriza" in text or es_seguro:
        autenticado = True
        # Encendido automático del semáforo al entrar
        canvas.itemconfig(temp, fill="red")
        canvas.itemconfig(prox, fill="green")
        canvas.itemconfig(energia, fill="yellow")
        
        resultado_label.config(text="✅ Identidad confirmada. Semáforo INICIADO.", fg="#00ffcc")
        estado_label.config(text="Seguridad: Desbloqueado 🔓", fg="#00ffcc")
        return # Salimos para evitar procesar otros comandos en la misma frase si no es necesario

    # --- 2. CONTROL POST-DESBLOQUEO (Solo si ya está autenticado) ---
    if autenticado:
        colores_disponibles = {
            "rojo": "red", "verde": "green", "azul": "blue", 
            "amarillo": "yellow", "blanco": "white", "cian": "cyan"
        }

        # Lógica para cambiar colores específicos después del inicio
        if "luz" in text or "sensor" in text:
            color_elegido = "grey20" 
            for nombre, valor in colores_disponibles.items():
                if nombre in text:
                    color_elegido = valor
                    break

            if "uno" in text or "1" in text:
                canvas.itemconfig(temp, fill=color_elegido)
            elif "dos" in text or "2" in text:
                canvas.itemconfig(prox, fill=color_elegido)
            elif "tres" in text or "3" in text:
                canvas.itemconfig(energia, fill=color_elegido)
            
            resultado_label.config(text=f"Ajuste manual: {text}")

        # Comando para apagar todo y bloquear de nuevo
        elif "detener" in text or "apagar" in text:
            autenticado = False
            canvas.itemconfig(temp, fill="grey20")
            canvas.itemconfig(prox, fill="grey20")
            canvas.itemconfig(energia, fill="grey20")
            resultado_label.config(text="Sistema detenido y bloqueado")
            estado_label.config(text="Seguridad: Bloqueado 🔒", fg="orange")

    else:
        # Mensaje si intentas hablar sin haberte identificado primero
        resultado_label.config(text="🔒 Identidad requerida para iniciar semáforo", fg="red")