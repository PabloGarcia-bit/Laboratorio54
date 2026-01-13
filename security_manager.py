import datetime

# Perfil autorizado: En este caso, simulamos que el usuario "Admin" 
# tiene una frase secreta para desbloquear comandos sensibles.
USUARIO_AUTORIZADO = "admin"
CLAVE_VOZ_AUTORIZADA = "pablo autoriza control"

def verificar_hablante(texto):
    """
    Simula la verificación de identidad. 
    En un entorno real sería biometría, aquí validamos una frase de acceso.
    """
    es_valido = CLAVE_VOZ_AUTORIZADA in texto.lower()
    registrar_evento(es_valido, texto)
    return es_valido

def registrar_evento(exito, comando):
    """Guarda un historial de intentos en un archivo de texto."""
    fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    estado = "ACCESO CONCEDIDO" if exito else "ACCESO DENEGADO"
    
    with open("registro_seguridad.txt", "a", encoding="utf-8") as f:
        f.write(f"[{fecha_hora}] Estado: {estado} | Audio detectado: '{comando}'\n")