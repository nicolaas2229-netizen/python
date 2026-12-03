class Mascota:
    reino = "Animal"
    total_mascotas = 0

    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        Mascota.total_mascotas += 1

    @classmethod
    def mostrar_total(cls):
        print(f"Hay {cls.total_mascotas} mascotas registradas")


if __name__ == "__main__":
    m1 = Mascota("Firulais", "perro")
    m2 = Mascota("Michi", "gato")
    m3 = Mascota("Piolín", "pájaro")

    print(f"Total de mascotas: {Mascota.total_mascotas}")
    print(m1.reino, m2.reino)
    print(m1.nombre, m2.nombre, m3.nombre)

    # Reto final
    Mascota.mostrar_total()
    # Respuesta reto final:
    # Si borras un objeto con `del m1`, solo se elimina la referencia en memoria,
    # pero el contador de clase `total_mascotas` no se decrementa automáticamente.
    # Para solucionarlo, se puede implementar `__del__` decrementando el contador
    # o llevar un registro/lista de instancias activas.
