"""
Prueba del protocolo SCP sin utilizar red.
"""

from scp.link.frame import SCPFrame

frame = SCPFrame(

    source=10,

    destination=20,

    payload=b"Hola Mundo",

    sequence=1,
)

print()

print("Creando trama...")

raw = frame.serialize()

print("Serializada correctamente")

print()

print("Tamaño:", len(raw), "bytes")

print()

print("Reconstruyendo...")

new_frame = SCPFrame.deserialize(raw)

new_frame.dump()

print("TEST PASSED")
