from data import ESTACIONES, CONEXIONES
from busqueda import BusquedaRutas


def main():

    sistema = BusquedaRutas(
        ESTACIONES,
        CONEXIONES
    )

    print("=" * 55)
    print("       SISTEMA INTELIGENTE DE BÚSQUEDA DE RUTAS")
    print("=" * 55)

    print("\nEstaciones disponibles:")

    for i, estacion in enumerate(ESTACIONES, 1):
        print(f"{i}. {estacion}")

    origen = input(
        "\nIngrese la estación de origen: "
    ).strip()

    destino = input(
        "Ingrese la estación de destino: "
    ).strip()

    resultado = sistema.dijkstra(
        origen,
        destino
    )

    print("\n" + "=" * 55)
    print("                 RESULTADO DEL SISTEMA")
    print("=" * 55)

    if resultado:

        print("\nRUTA ÓPTIMA ENCONTRADA\n")

        tiempo_acumulado = 0

        for i, tramo in enumerate(
            resultado["tramos"], 1
        ):

            tiempo_acumulado += tramo["tiempo"]

            print(f"TRAMO {i}")
            print(
                f"  Origen: {tramo['origen']}"
            )
            print(
                f"  Destino: {tramo['destino']}"
            )
            print(
                f"  Tiempo de desplazamiento: "
                f"{tramo['tiempo']} minutos"
            )
            print(
                f"  Tiempo acumulado: "
                f"{tiempo_acumulado} minutos"
            )

            print("-" * 40)

        print("\nRESUMEN DEL RECORRIDO")

        print(
            f"Estación inicial: {resultado['ruta'][0]}"
        )

        print(
            f"Estación final: {resultado['ruta'][-1]}"
        )

        print(
            f"Cantidad de estaciones visitadas: "
            f"{len(resultado['ruta'])}"
        )

        print(
            f"Cantidad de desplazamientos: "
            f"{len(resultado['tramos'])}"
        )

        print(
            f"Tiempo total estimado: "
            f"{resultado['tiempo_total']} minutos"
        )

        print(
            f"Tiempo total en horas: "
            f"{resultado['tiempo_total'] // 60} horas "
            f"y {resultado['tiempo_total'] % 60} minutos"
        )

    else:

        print("\nNo se encontró una ruta válida.")

        print(
            "Verifique las estaciones o las conexiones disponibles."
        )

    print("\n" + "=" * 55)


if __name__ == "__main__":
    main()