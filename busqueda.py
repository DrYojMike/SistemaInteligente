import heapq

from reglas import MotorReglas


class BusquedaRutas:

    def __init__(self, estaciones, conexiones):

        self.estaciones = estaciones
        self.conexiones = conexiones
        self.reglas = MotorReglas()

    def dijkstra(self, origen, destino):

        if not self.reglas.estacion_existe(
            origen, self.estaciones
        ):
            return None

        if not self.reglas.estacion_existe(
            destino, self.estaciones
        ):
            return None

        cola = [(0, origen, [origen])]

        distancias = {origen: 0}

        # Guardar el tiempo de cada conexión.
        padres = {}

        while cola:

            tiempo, actual, camino = heapq.heappop(cola)

            if tiempo > distancias.get(
                actual, float("inf")
            ):
                continue

            if self.reglas.destino_alcanzado(
                actual, destino
            ):

                # Reconstruir los tiempos de cada tramo.
                tramos = []

                for i in range(1, len(camino)):

                    anterior = camino[i - 1]
                    siguiente = camino[i]

                    tiempo_tramo = padres[siguiente][1]

                    tramos.append({

                        "origen": anterior,
                        "destino": siguiente,
                        "tiempo": tiempo_tramo

                    })

                return {

                    "ruta": camino,

                    "tramos": tramos,

                    "tiempo_total": tiempo

                }

            for conexion in self.conexiones.get(
                actual, []
            ):

                if not self.reglas.conexion_valida(
                    actual, conexion, self.estaciones
                ):
                    continue

                siguiente = conexion["destino"]

                if not self.reglas.estacion_no_visitada(
                    siguiente, camino
                ):
                    continue

                nuevo_tiempo = (
                    tiempo + conexion["tiempo"]
                )

                if nuevo_tiempo < distancias.get(
                    siguiente, float("inf")
                ):

                    distancias[siguiente] = nuevo_tiempo

                    padres[siguiente] = (
                        actual,
                        conexion["tiempo"]
                    )

                    nuevo_camino = camino + [siguiente]

                    heapq.heappush(
                        cola,
                        (
                            nuevo_tiempo,
                            siguiente,
                            nuevo_camino
                        )
                    )

        return None