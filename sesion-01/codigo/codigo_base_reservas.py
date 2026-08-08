# =========================================================
# Sistema de Reservas de Salas de Estudio — versión monolítica
# Desarrollo Web · Sesión 1 · Arquitectura SOA
#
# Todo el comportamiento vive en funciones sueltas que leen
# y escriben directamente sobre el mismo estado global.
# Ese es justamente el problema que vamos a resolver hoy.
# =========================================================

# ---- "Base de datos" en memoria (estado global compartido) ----
SALAS = {
    101: {"nombre": "Sala A", "capacidad": 4},
    102: {"nombre": "Sala B", "capacidad": 6},
    103: {"nombre": "Sala C", "capacidad": 2},
}

RESERVAS = []  # cada reserva: dict con sala_id, usuario, fecha, hora_inicio, hora_fin


def validar_datos_reserva(sala_id, usuario, fecha, hora_inicio, hora_fin):
    """Valida que los datos básicos de la reserva sean correctos."""
    if sala_id not in SALAS:
        print(f"[ERROR] La sala {sala_id} no existe.")
        return False
    if not usuario or not usuario.strip():
        print("[ERROR] Debe indicar el usuario que reserva.")
        return False
    if hora_inicio >= hora_fin:
        print("[ERROR] La hora de inicio debe ser antes que la hora de fin.")
        return False
    return True


def verificar_disponibilidad(sala_id, fecha, hora_inicio, hora_fin):
    """Revisa, contra RESERVAS, si la sala está libre en ese horario."""
    for reserva in RESERVAS:
        if reserva["sala_id"] != sala_id or reserva["fecha"] != fecha:
            continue
        # hay cruce de horario
        if hora_inicio < reserva["hora_fin"] and hora_fin > reserva["hora_inicio"]:
            print(f"[ERROR] La sala {sala_id} ya está reservada en ese horario.")
            return False
    return True


def registrar_reserva(sala_id, usuario, fecha, hora_inicio, hora_fin):
    """Agrega la reserva directamente a la lista global RESERVAS."""
    RESERVAS.append({
        "sala_id": sala_id,
        "usuario": usuario,
        "fecha": fecha,
        "hora_inicio": hora_inicio,
        "hora_fin": hora_fin,
    })
    print(f"[OK] Reserva registrada para {usuario} en sala {sala_id}.")


def enviar_notificacion(usuario, mensaje):
    """Simula el envío de una notificación (por ahora solo imprime)."""
    print(f"[NOTIFICACION a {usuario}] {mensaje}")


def reservar_sala(sala_id, usuario, fecha, hora_inicio, hora_fin):
    """
    Función orquestadora: hace TODO en secuencia, mezclando
    validación, reglas de negocio, persistencia y notificación
    en un mismo flujo, todas tocando el mismo estado global.
    """
    if not validar_datos_reserva(sala_id, usuario, fecha, hora_inicio, hora_fin):
        return False

    if not verificar_disponibilidad(sala_id, fecha, hora_inicio, hora_fin):
        return False

    registrar_reserva(sala_id, usuario, fecha, hora_inicio, hora_fin)
    nombre_sala = SALAS[sala_id]["nombre"]
    enviar_notificacion(usuario, f"Tu reserva en {nombre_sala} el {fecha} fue confirmada.")
    return True


# ---- Prueba rápida ----
if __name__ == "__main__":
    reservar_sala(101, "Samir", "2026-08-08", "13:00", "14:00")
    reservar_sala(101, "Otro Usuario", "2026-08-08", "13:30", "14:30")  # debe chocar
    reservar_sala(999, "Samir", "2026-08-08", "10:00", "11:00")        # sala inexistente
