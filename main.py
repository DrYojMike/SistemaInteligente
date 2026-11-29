from data import ESTACIONES, CONEXIONES
from busqueda import BusquedaRutas


def main():

    sistema = BusquedaRutas(
        ESTACIONES,
        CONEXIONES
    )

    print("=" * 45)
    print(" SISTEMA INTELIGENTE DE BÚSQUEDA DE RUTAS")
    print("=" * 45)

    print("\nEstaciones disponibles:")

    for estacion in ESTACIONES:
        print(f"- {estacion}")

    origen = input("\nIngrese la estación de origen: ")
    destino = input("Ingrese la estación de destino: ")

    resultado = sistema.dijkstra(origen, destino)

    print("\nRESULTADO DEL SISTEMA")
    print("-" * 45)

    if resultado:

        print("Ruta encontrada:")

        for i, estacion in enumerate(resultado["ruta"], 1):
            print(f"{i}. {estacion}")

        print(
            f"\nTiempo total estimado: "
            f"{resultado['tiempo_total']} minutos"
        )

    else:
        print("No se encontró una ruta válida.")


if __name__ == "__main__":
    main()