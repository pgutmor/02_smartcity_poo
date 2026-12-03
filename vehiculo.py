
class Vehiculo:
    """Clase base de los vehículos eléctricos."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float):
        self.matricula = matricula
        self.modelo = modelo
        self.capacidad_kwh = capacidad_kwh
        self._nivel_bateria = 100.0
        self._kilometros_totales = 0.0

    @property
    def nivel_bateria(self) -> float:
        return self._nivel_bateria

    @nivel_bateria.setter
    def nivel_bateria(self, nuevo_nivel: float):
        if nuevo_nivel < 0 or nuevo_nivel > 100:
            raise ValueError("La batería debe estar entre 0 y 100.")
        self._nivel_bateria = nuevo_nivel

    @property
    def kilometros_totales(self) -> float:
        return self._kilometros_totales

    @kilometros_totales.setter
    def kilometros_totales(self, nuevos_km: float):
        if nuevos_km < self._kilometros_totales:
            raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
        self._kilometros_totales = nuevos_km

    def conducir(self, distancia_km: float) -> bool:
        if distancia_km < 0:
            raise ValueError("La distancia no puede ser negativa.")
        energia = distancia_km * 0.15
        porcentaje = (energia / self.capacidad_kwh) * 100

        if self.nivel_bateria >= porcentaje:
            self.nivel_bateria -= porcentaje
            self.kilometros_totales += distancia_km
            return True
        return False

    def recargar(self, energia_kwh: float) -> float:
        if energia_kwh < 0:
            raise ValueError("La energía no puede ser negativa.")
        porcentaje = (energia_kwh / self.capacidad_kwh) * 100
        self.nivel_bateria = min(100.0, self.nivel_bateria + porcentaje)
        return self.nivel_bateria

    def obtener_estado(self) -> str:
        return (f"[{self.matricula}] {self.modelo} | "
                f"Batería: {self.nivel_bateria:.1f}% | "
                f"Total: {self.kilometros_totales} km")


class CocheElectrico(Vehiculo):
    """Clase especializada para coches eléctricos."""

    def __init__(self, matricula: str, modelo: str,
                 capacidad_kwh: float, plazas: int = 5):
        super().__init__(matricula, modelo, capacidad_kwh)
        self.plazas = plazas

    def obtener_estado(self) -> str:
        estado = super().obtener_estado()
        return f"{estado} | Plazas: {self.plazas}"


class PatineteElectrico(Vehiculo):
    """Clase especializada para patinetes eléctricos."""

    def __init__(self, matricula: str, modelo: str,
                 capacidad_kwh: float, velocidad_maxima_kmh: float = 25.0):
        super().__init__(matricula, modelo, capacidad_kwh)

<<<<<<< Updated upstream
        return self.nivel_bateria
=======
        if velocidad_maxima_kmh > 25.0:
            raise ValueError("La velocidad máxima legal en ciudad es 25 km/h.")

        self.velocidad_maxima_kmh = velocidad_maxima_kmh

    def conducir(self, distancia_km: float) -> bool:
        if distancia_km < 0:
            raise ValueError("La distancia no puede ser negativa.")
        energia = distancia_km * 0.02
        porcentaje = (energia / self.capacidad_kwh) * 100

        if self.nivel_bateria >= porcentaje:
            self.nivel_bateria -= porcentaje
            self.kilometros_totales += distancia_km
            return True
        return False

    def obtener_estado(self) -> str:
        estado = super().obtener_estado()
        return f"{estado} | Vel. Máx: {self.velocidad_maxima_kmh} km/h"
>>>>>>> Stashed changes
