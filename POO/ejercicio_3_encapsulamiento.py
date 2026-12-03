class Mascota:
    def __init__(self, nombre, dueno, edad=0, peso=1.0):
        self.nombre = nombre       # Público
        self._dueno = dueno        # Protegido por convención
        self.__edad = 0            # Privado (name mangling)
        self.__peso = 1.0          # Privado (reto final)
        self.set_edad(edad)
        self.set_peso(peso)

    def get_edad(self):
        return self.__edad

    def set_edad(self, nueva_edad):
        if nueva_edad >= 0:
            self.__edad = nueva_edad
        else:
            print("Error: la edad no puede ser negativa")

    def get_peso(self):
        return self.__peso

    def set_peso(self, nuevo_peso):
        if 0 < nuevo_peso <= 100:
            self.__peso = nuevo_peso
        else:
            print("Error: el peso debe ser mayor que 0 y no superar los 100 kg")


if __name__ == "__main__":
    m = Mascota("Firulais", "Ana")
    print(m.nombre)
    print(m._dueno)
    m.set_edad(-5)
    m.set_edad(4)
    print(m.get_edad())

    try:
        print(m.__edad)
    except AttributeError as e:
        print("Error al acceder directamente a m.__edad:", e)

    # Reto final
    m.set_peso(120)
    m.set_peso(18.5)
    print("Peso actual:", m.get_peso())
