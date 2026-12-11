class Automovil:
    def __init__(
        self, marca: str, modelo: str, anio: int, velocidad: int = 0
    ) -> None:
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.velocidad = velocidad

    def acelerar(self, incremento: int) -> None:
        if incremento > 0:
            self.velocidad += incremento

    def mostrar_informacion(self) -> str:
        return (
            f"{self.marca} {self.modelo} ({self.anio}) - "
            f"Velocidad: {self.velocidad} km/h"
        )


def main() -> None:
    auto_1 = Automovil("Toyota", "Corolla", 2022)
    auto_2 = Automovil("Chevrolet", "Spark", 2020, 20)

    auto_1.acelerar(30)
    auto_2.acelerar(15)

    print(auto_1.mostrar_informacion())
    print(auto_2.mostrar_informacion())


if __name__ == "__main__":
    main()