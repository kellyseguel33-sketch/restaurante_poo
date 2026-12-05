import bcrypt
import re
from datos.modelos.cliente import Cliente
import maskpass
from prettytable import PrettyTable
import negocio as neg
from auxiliares import mensaje_error, nombre_app, version_app
from auxiliares.validaciones import solicitar_correo

def mostrar_listado_clientes():
    try:
        print(f'\n{nombre_app} {version_app} - Listado de clientes / usuarios')
        tabla = PrettyTable()
        tabla = neg.negocio_cliente.procesar_listado_clientes(tabla)
        print(tabla)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def crear_cliente():
    try:
        print(f'\n{nombre_app} {version_app} - Registrar cliente / usuario')
        rut = input('ingrese el RUT: ').strip()
        nombre = input('Ingrese el nombre: ').strip()
        apellido = input('Ingrese el apellido: ').strip()
        correo = solicitar_correo()
        telefono = input('ingrese el telefono : ').strip()
        clave = maskpass.askpass(prompt='Ingrese la contraseña: ', mask='*')

        neg.negocio_cliente.crear_objeto_cliente(rut, nombre, apellido, correo, telefono, clave)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def modificar_cliente():
    mostrar_listado_clientes()
    try:
        entrada_id = input('Ingrese el ID del cliente / usuario a modificar: ').strip()
        if not entrada_id.isdigit():
            print('Debe ingresar un ID numérico válido.')
            return

        id_cliente = int(entrada_id)
        cliente = neg.negocio_cliente.obtener_cliente_por_id(id_cliente)
        if not cliente:
            print('No se encontró un cliente / usuario con ese ID.')
            return

        nombre = input(f'Nuevo nombre ({cliente.nombre}): ').strip()
        apellido = input(f'nuevo apellido ({cliente.apellido}): ').strip()
        correo = input(f'Nuevo correo ({cliente.correo}): ').strip()
        clave = maskpass.askpass(
            prompt='Nueva contraseña (dejar vacío para mantener): ',
            mask='*'
        )

        neg.negocio_cliente.modificar_objeto_cliente(nombre, apellido, correo, clave, cliente)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def eliminar_cliente():
    mostrar_listado_clientes()
    try:
        entrada_id = input('Ingrese el ID del cliente / usuario a eliminar: ').strip()
        if not entrada_id.isdigit():
            print('Debe ingresar un ID numérico válido.')
            return

        id_cliente = int(entrada_id)
        neg.negocio_cliente.eliminar_objeto_cliente(id_cliente)
    except Exception as error:
        print(f'{mensaje_error}{error}')
