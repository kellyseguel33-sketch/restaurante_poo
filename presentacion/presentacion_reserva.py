from prettytable import PrettyTable
from auxiliares import mensaje_error
from negocio import procesar_listado_reservas
from datos.repositorio.repositorio_reserva import obtener_reserva_por_id
from negocio import crear_objeto_reserva, modificar_objeto_reserva

def mostrar_listado_reservas():
    try:
        tabla_reservas = PrettyTable()
        tabla_reservas = procesar_listado_reservas(tabla_reservas)
        print(tabla_reservas)
    except Exception as error:
        print(f'{mensaje_error}{error}')

def crear_reserva():
    fecha, hora, cantidad_personas, id_restaurante, id_cliente, id_mesa, id_estado_reserva = '', '', '', '', '', '', ''
    
    while fecha == '':
        fecha = input('Ingrese fecha (YYYY-MM-DD): ')
    while hora == '':
        hora = input('Ingrese hora (ej. 20:00): ')
    while cantidad_personas == '':
        cantidad_personas = input('Ingrese cantidad de personas: ')
    while id_restaurante == '':
        id_restaurante = input('Ingrese ID del restaurante: ')
    while id_cliente == '':
        id_cliente = input('Ingrese ID del cliente: ')
    while id_estado_reserva == '':
        id_estado_reserva = input('Ingrese ID del estado de reserva: ')
        
    id_mesa = input('Ingrese ID de la mesa [o ENTER para omitir]: ')
    
    crear_objeto_reserva(
        fecha, 
        hora, 
        int(cantidad_personas), 
        int(id_restaurante), 
        int(id_cliente), 
        int(id_mesa) if id_mesa != '' else None, 
        int(id_estado_reserva)
    )

def solicitar_id_reserva():
    valor = input('ingrese el id de la reserva a modificar:')
    if not valor.isdigit():
        print('error: el id debe ser un numero valido.')
        return None
    return int(valor)

def solicitar_nuevos_datos_reserva(reserva):
    print('Ingrese los nuevos datos de la reserva (deje en blanco para mantener el valor actual):')
    nueva_fecha = input(f'Fecha (actual: {reserva.fecha}): ') or reserva.fecha
    nueva_hora = input(f'Hora (actual: {reserva.hora}): ') or reserva.hora
    nueva_cantidad_personas = input(f'Cantidad de personas (actual: {reserva.cantidad_personas}): ') or reserva.cantidad_personas
    nuevo_id_restaurante = input(f'ID del restaurante (actual: {reserva.id_restaurante}): ') or reserva.id_restaurante
    nuevo_id_cliente = input(f'ID del cliente (actual: {reserva.id_cliente}): ') or reserva.id_cliente
    nuevo_id_mesa = input(f'ID de la mesa (actual: {reserva.id_mesa}): ') or reserva.id_mesa
    nuevo_id_estado_reserva = input(f'ID del estado de reserva (actual: {reserva.id_estado_reserva}): ') or reserva.id_estado_reserva

    return {
        'fecha': nueva_fecha,
        'hora': nueva_hora,
        'cantidad_personas': int(nueva_cantidad_personas),
        'id_restaurante': int(nuevo_id_restaurante),
        'id_cliente': int(nuevo_id_cliente),
        'id_mesa': int(nuevo_id_mesa) if nuevo_id_mesa != '' else None,
        'id_estado_reserva': int(nuevo_id_estado_reserva)
    }

def modoficar_reserva():
    reserva_id = solicitar_id_reserva()
    if reserva_id is None:
        return

    reserva = obtener_reserva_por_id(reserva_id)
    if reserva is None:
        print('no se encontro una reserva con ese id')
        return

datos = solicitar_nuevos_datos_reserva(reserva)
actualizada = actualizar_reserva(reserva_id, datos)

if actualizada:
    print("reserva modificada correctamente")
else:
    print("no fue posible modificar la reserva")

def eliminar_reserva():
    mostrar_listado_reservas()
    id_r = input('Ingrese ID de la reserva a eliminar: ')
    reserva = obtener_reserva_por_id(id_r)
    if reserva:
        print('Se eliminará la reserva:')
        print(f'Reserva N° {reserva.id_reserva} - Fecha: {reserva.fecha} a las {reserva.hora}')
        confirmacion = input('¿Está seguro de eliminar? (s/n): ').lower()
        if confirmacion == 's':
            try:
                reserva.delete_instance()
                print('¡Reserva eliminada con éxito!')
            except Exception as error:
                print(f'{mensaje_error}{error}')
        else:
            print('Operación cancelada.')

def imprimir_boleta_reserva(guardar_archivo: bool = False):
    mostrar_listado_reservas()
    id_r = input('Ingrese ID de la reserva para emitir boleta: ').strip()
    if not id_r.isdecimal():
        print('Debe ingresar un ID numérico válido.')
        return

    boleta = neg.generar_boleta_reserva(int(id_r), precio_por_persona=0)
    if not boleta:
        print('No se encontró la reserva indicada.')
        return

    print('\n' + boleta)

    if guardar_archivo:
        nombre_archivo = f'boleta_reserva_{id_r}.txt'
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write(boleta)
        print(f'\nBoleta guardada en "{nombre_archivo}".')