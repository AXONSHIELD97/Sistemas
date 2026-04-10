# MÓDULO: GENERADOR DE ACCESO AXON (Sello de Sincronía)
import pyqrcode # Necesitarás instalar esta librería en Pydroid

def generar_sello_axon(id_semilla, tipo_activo):
    # Creamos el enlace que cierra la 'puerta abierta'
    datos = f"AXON-SHIELD: Acceso Autorizado | Semilla: {id_semilla} | Activo: {tipo_activo}"
    qr = pyqrcode.create(datos)
    qr.png(f'sello_{id_semilla}.png', scale=8)
    print(f"Sello generado para {id_semilla}. Puerta cerrada.")

# Ejemplo de uso mañana en la concesionaria:
# generar_sello_axon("Vendedor_01", "Civic_2026")
