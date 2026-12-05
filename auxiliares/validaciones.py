import re
from auxiliares import mensaje_error


def solicitar_correo(mensaje='Ingrese el correo electrónico: '):
    while True:
        try:
            correo = input(mensaje).strip()
            if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', correo):
                return correo
            print('Ingrese un correo electrónico válido (ejemplo: nombre@correo.cl).')
        except Exception as error:
            print(f'{mensaje_error}{error}')


def solicitar_texto_no_vacio(mensaje):
    while True:
        try:
            texto = input(mensaje).strip()
            if texto:
                return texto
            print('Este campo no puede quedar vacío.')
        except Exception as error:
            print(f'{mensaje_error}{error}')


def solicitar_entero_positivo(mensaje):
    while True:
        try:
            valor = input(mensaje).strip()
            if valor.isdigit() and int(valor) > 0:
                return int(valor)
            print('Debe ingresar un número entero mayor a 0.')
        except Exception as error:
            print(f'{mensaje_error}{error}')


def solicitar_hora(mensaje='Ingrese la hora (HH:MM, ej. 14:30): '):
    while True:
        try:
            hora = input(mensaje).strip()
            if re.match(r'^([01]\d|2[0-3]):[0-5]\d$', hora):
                return hora
            print('Ingrese una hora válida en formato HH:MM (00:00 a 23:59).')
        except Exception as error:
            print(f'{mensaje_error}{error}')