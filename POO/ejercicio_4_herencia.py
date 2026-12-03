class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(f"{self.nombre} está comiendo")


class Perro(Mascota):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau!")


class Gato(Mascota):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    def maullar(self):
        print(f"{self.nombre} dice: ¡Miau!")


class Cachorro(Perro):
    def jugar(self):
        print(f"{self.nombre} está jugando")


if __name__ == "__main__":
    perro = Perro("Firulais", "Criollo")
    gato = Gato("Michi", "Negro")

    perro.comer()
    perro.ladrar()
    gato.comer()
    gato.maullar()

    # Reto final
    cachorro = Cachorro("Toby", "Labrador")
    cachorro.comer()
    cachorro.ladrar()
    cachorro.jugar()
    # Respuesta reto final:
    # `Cachorro` hereda directamente de `Perro` y, a través de esa cadena
    # (herencia multinivel), también hereda de `Mascota` (y de `object`).
