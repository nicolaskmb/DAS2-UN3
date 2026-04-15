class Frete:

    def __init__(self, peso, distancia, tipo_cliente):
        self.peso = peso
        self.distancia = distancia
        self.tipo_cliente = tipo_cliente

    def calcular(self):
        self.validar()

        valor_base = 10

        if self.peso <= 1:
            valor_peso = 5
        elif self.peso <= 5:
            valor_peso = 10
        else:
            valor_peso = 20

        valor_distancia = self.distancia * 0.5

        total = valor_base + valor_peso + valor_distancia

        if self.tipo_cliente == "VIP":
            total = total * 0.8

        if total < 15:
            total = 15

        return round(total, 2)

    def validar(self):
        self._validar_peso()
        self._validar_distancia()

    def _validar_peso(self):
        if self.peso is None or self.peso <= 0:
            raise ValueError("Peso inválido")

    def _validar_distancia(self):
        if self.distancia is None or self.distancia <= 0:
            raise ValueError("Distância inválida")