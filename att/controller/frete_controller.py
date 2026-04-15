from frete import Frete


class FreteController:

    def calcular_frete(self, request):
        try:
            peso = request.get("peso")
            distancia = request.get("distancia")
            tipo_cliente = request.get("tipo_cliente")  # NORMAL | VIP

            frete = Frete(peso, distancia, tipo_cliente)
            total = frete.calcular()

            return {
                "peso": peso,
                "distancia": distancia,
                "tipo_cliente": tipo_cliente,
                "valor_frete": total,
                "status_code": 200
            }

        except ValueError as e:
            return {
                "erro": str(e),
                "status_code": 400
            }

        except Exception as e:
            return {
                "erro": str(e),
                "status_code": 500
            }