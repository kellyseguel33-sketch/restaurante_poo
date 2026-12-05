from datos.modelos.reserva import Reserva
from auxiliares import mensaje_error

def listado_reserva():
    try:
        estados = Reserva.select()
        if estados:
            return estados
    except Exception as error:
        print(f'{mensaje_error}{error}')

def obtener_reserva_por_id(id_reserva):
    try:
        reserva = Reserva.get(Reserva.id_reserva == id_reserva)
        if reserva:
            return reserva
    except Exception as error:
        print(f'{mensaje_error}{error}')

def guardar_reserva(reserva: Reserva):
    try:
        respuesta = reserva.save()
        if respuesta:
            print(f'Se ha guardado con éxito la reserva, ID: {reserva.id_reserva}')
            return reserva
    except Exception as error:
        print(f'{mensaje_error}{error}')

