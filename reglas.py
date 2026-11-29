class MotorReglas:

    @staticmethod
    def estacion_existe(estacion, estaciones):
        return estacion in estaciones

    @staticmethod
    def conexion_valida(origen, conexion, estaciones):

        destino = conexion["destino"]

        if destino not in estaciones:
            return False

        if not conexion["activa"]:
            return False

        if (
            not isinstance(conexion["tiempo"], (int, float))
            or isinstance(conexion["tiempo"], bool)
            or conexion["tiempo"] <= 0
        ):
            return False

        return True

    @staticmethod
    def destino_alcanzado(actual, destino):
        return actual == destino

    @staticmethod
    def estacion_no_visitada(estacion, visitadas):
        return estacion not in visitadas