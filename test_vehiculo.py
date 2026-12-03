
from vehiculo import Vehiculo, CocheElectrico, PatineteElectrico

# PRUEBA 1: CREAR VEHÍCULOS
coche1 = Vehiculo("1234-BBB", "Urban-E", 40.0)
coche2 = Vehiculo("5678-FFF", "EcoVan", 75.0)

print("--- ESTADO INICIAL ---")
print(coche1.obtener_estado())
print(coche2.obtener_estado())

# PRUEBA 2: CONDUCIR
print("\n--- VIAJE DE 100 KM ---")
coche1.conducir(100.0)
print(coche1.obtener_estado())
print(coche2.obtener_estado())

# PRUEBA 3: RECARGAR
print("\n--- RECARGA ---")
coche1.recargar(10.0)
print(coche1.obtener_estado())

# PRUEBA 4: SOBRECARGA
print("\n--- INTENTO DE SOBRECARGA ---")
coche1.recargar(100.0)
print(coche1.obtener_estado())

# PRUEBA 5: BATERÍA NEGATIVA
print("\n--- BATERÍA NEGATIVA ---")
try:
    coche1.nivel_bateria = -25.0
    print("❌ FALLO: Permitió batería negativa.")
except ValueError as error:
    print("✅ ÉXITO:", error)

# PRUEBA 6: REDUCIR KILÓMETROS
print("\n--- REDUCIR KILÓMETROS ---")
try:
    coche1.kilometros_totales = 10.0
    print("❌ FALLO: Permitió reducir kilómetros.")
except ValueError as error:
    print("✅ ÉXITO:", error)

# PRUEBA 7: CREAR COCHE ELÉCTRICO
print("\n--- COCHE ELÉCTRICO ---")
coche = CocheElectrico("3456-LMN", "Urban-SUV", 50.0, plazas=5)
print(coche.obtener_estado())

# PRUEBA 8: CREAR PATINETE
print("\n--- PATINETE ELÉCTRICO ---")
patinete = PatineteElectrico("PAT-001", "EcoKick", 0.5)
print(patinete.obtener_estado())

# PRUEBA 9: COMPARAR CONSUMOS
print("\n--- VIAJE DE 10 KM ---")
coche.conducir(10.0)
patinete.conducir(10.0)

print(coche.obtener_estado())
print(patinete.obtener_estado())

# PRUEBA 10: VELOCIDAD ILEGAL
print("\n--- VALIDACIÓN DE VELOCIDAD ---")
try:
    patinete_trucado = PatineteElectrico(
        "PAT-FAST", "SpeedMaster", 1.0, 45.0
    )
    print("❌ FALLO: Permitió superar los 25 km/h.")
except ValueError as error:
    print("✅ ÉXITO:", error)

print("\n--- FIN DE LAS PRUEBAS ---")

