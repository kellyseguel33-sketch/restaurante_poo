from prettytable import PrettyTable
from datos.repositorio.repositorio_reserva import guardar_reserva
from datos.modelos.reserva import Reserva
from datos.modelos.mesa import Mesa
from auxiliares import mensaje_error
from datetime import datetime
from datos.repositorio.repositorio_reserva import (obtener_reserva_por_id, listado_reserva, guardar_reserva)
from datos.modelos.reserva import Reserva
from auxiliares import mensaje_error

def procesar_listado_reservas(tabla: PrettyTable):
    if tabla:
        tabla.field_names = ['Id', 'Fecha', 'Hora', 'Personas', 'Restaurante', 'Cliente', 'Mesa', 'Estado']
        lista_reservas = listado_reserva()
        if lista_reservas:
            for reserva in lista_reservas:
                tabla.add_row([
                    reserva.id_reserva,
                    reserva.fecha,
                    reserva.hora,
                    reserva.cantidad_personas,
                    reserva.id_restaurante,
                    reserva.id_cliente,
                    reserva.id_mesa,
                    reserva.id_estado_reserva
                ])
            return tabla


def obtener_mesas_disponibles(fecha, hora):
    try:
        mesas_ocupadas_ids = (
            Reserva.select(Reserva.id_mesa)
            .where(
                (Reserva.fecha == fecha) & 
                (Reserva.hora == hora) & 
                (Reserva.id_mesa.is_null(False))
            )
        ) 
        ids_ocupados = [r.id_mesa for r in mesas_ocupadas_ids]

        if ids_ocupados:
            mesas_disponibles = Mesa.select().where(~Mesa.id_mesa.in_(ids_ocupados))
        else:
            mesas_disponibles = Mesa.select()
            
        return mesas_disponibles
    except Exception as error:
        print(f'Error al consultar mesas disponibles: {error}')
        return []


def crear_objeto_reserva(fecha, hora: str, cantidad_personas: int, id_restaurante: int, id_cliente: int, id_mesa: int, id_estado_reserva: int):
    try:
        reserva = Reserva()
        reserva.fecha = fecha
        reserva.hora = hora
        reserva.cantidad_personas = int(cantidad_personas)
        reserva.id_restaurante = int(id_restaurante)
        reserva.id_cliente = int(id_cliente)
        reserva.id_mesa = int(id_mesa) if str(id_mesa) != '' and str(id_mesa).strip() != '' else None
        reserva.id_estado_reserva = int(id_estado_reserva)
        guardar_reserva(reserva)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def modificar_objeto_reserva(fecha, hora: str, cantidad_personas: int, id_restaurante: int, id_cliente: int, id_mesa: int, id_estado_reserva: int, reserva: Reserva):
    try:
        if fecha != '' and reserva.fecha != fecha:
            reserva.fecha = fecha
        if hora != '' and reserva.hora != hora:
            reserva.hora = hora
        if cantidad_personas != '' and reserva.cantidad_personas != int(cantidad_personas):
            reserva.cantidad_personas = int(cantidad_personas)
        if id_restaurante != '' and reserva.id_restaurante != int(id_restaurante):
            reserva.id_restaurante = int(id_restaurante)
        if id_cliente != '' and reserva.id_cliente != int(id_cliente):
            reserva.id_cliente = int(id_cliente)
        if id_mesa != '' and reserva.id_mesa != int(id_mesa):
            reserva.id_mesa = int(id_mesa)
        if id_estado_reserva != '' and reserva.id_estado_reserva != int(id_estado_reserva):
            reserva.id_estado_reserva = int(id_estado_reserva)

        return guardar_reserva(reserva)
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return None


def actualizar_objeto_reserva(reserva_id, datos):
    try:
        reserva = obtener_reserva_por_id(reserva_id)
        if not reserva:
            print('No se encontró una reserva con ese ID.')
            return None

        return modificar_objeto_reserva(
            datos.get('fecha', ''),
            datos.get('hora', ''),
            datos.get('cantidad_personas', ''),
            datos.get('id_restaurante', ''),
            datos.get('id_cliente', ''),
            datos.get('id_mesa', ''),
            datos.get('id_estado_reserva', ''),
            reserva,
        )
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return None

def generar_boleta_reserva(id_reserva):
    try:
        reserva = obtener_reserva_por_id(id_reserva)
        if not reserva:
            print('No se encontró una reserva con ese ID.')
            return None

        if reserva.id_mesa:
            mesa_texto = f'Mesa #{reserva.id_mesa}'
        else:
            mesa_texto = 'Sin asignar'

        boleta = (
            f'=== BOLETA DE RESERVA #{reserva.id_reserva} ===\n'
            f'Fecha: {reserva.fecha}\n'
            f'Hora: {reserva.hora}\n'
            f'Personas: {reserva.cantidad_personas}\n'
            f'Restaurante ID: {reserva.id_restaurante}\n'
            f'Cliente ID: {reserva.id_cliente}\n'
            f'{mesa_texto}\n'
            f'Estado ID: {reserva.id_estado_reserva}'
        )
        return boleta
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return None