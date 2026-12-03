class Mascota:
    def __init__(self, nombre, especie, edad=0):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y soy un {self.especie}")

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} ahora tiene {self.edad} años")


if __name__ == "__main__":
    m1 = Mascota("Firulais", "perro")
    m2 = Mascota("Michi", "gato")
    m1.presentarse()
    m2.presentarse()

    # Reto final
    m3 = Mascota("Firulais", "perro", edad=2)
    m3.cumplir_anios()
    m3.cumplir_anios()
