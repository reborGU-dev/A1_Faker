"""
Módulo generador de usuarios ficticios.

Este script genera una lista de perfiles de usuario con datos falsos
utilizando la librería Faker y los exporta a un archivo JSON,
siguiendo estrictamente las directrices de estilo PEP 8.
"""

import json
from typing import List, Dict, Any
from faker import Faker

# Constantes globales (PEP 8: deben ir en MAYÚSCULAS)
LOCALE = 'es_ES'
TOTAL_REGISTROS = 50
NOMBRE_ARCHIVO = 'usuarios_ficticios.json'

# Inicialización del generador (nivel de módulo)
fake = Faker(LOCALE)


def crear_registros_ficticios(cantidad: int) -> List[Dict[str, Any]]:
    """
    Genera una lista de diccionarios con información de usuarios.

    Args:
        cantidad (int): Número de registros a generar.

    Returns:
        List[Dict[str, Any]]: Lista de diccionarios con datos de usuarios.
    """
    usuarios = []
    print(f"--- Iniciando generación de {cantidad} registros ---")

    for i in range(1, cantidad + 1):
        usuario = {
            "id": i,
            "nombre_completo": fake.name(),
            "email": fake.email(),
            "direccion": {
                "calle": fake.street_name(),
                "ciudad": fake.city(),
                "codigo_postal": fake.postcode(),
                "pais": fake.country()
            },
            "perfil": {
                "nombre_usuario": fake.user_name(),
                "biografia": fake.sentence(nb_words=10),
                "fecha_nacimiento": str(fake.date_of_birth(
                    minimum_age=18,
                    maximum_age=80
                )),
                "puesto_laboral": fake.job()
            }
        }
        usuarios.append(usuario)

    return usuarios


def exportar_a_json(datos: List[Dict[str, Any]], nombre_archivo: str) -> None:
    """
    Guarda la lista de datos en un archivo con formato JSON legible.

    Args:
        datos (list): La lista de diccionarios a guardar.
        nombre_archivo (str): La ruta o nombre del archivo destino.
    """
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
        print(f"✅ Éxito: Los datos se han guardado en '{nombre_archivo}'")
    except IOError as error:
        print(f"❌ Error de entrada/salida al exportar: {error}")


if __name__ == "__main__":
    # Generación de la información
    datos_generados = crear_registros_ficticios(TOTAL_REGISTROS)

    # Verificación en consola (solo el primer registro)
    if datos_generados:
        print("\nEjemplo del primer registro generado:")
        print(json.dumps(
            datos_generados[0],
            indent=2,
            ensure_ascii=False
        ))

    # Exportación a archivo
    exportar_a_json(datos_generados, NOMBRE_ARCHIVO)