from entidades.envio import Envio

class EnvioTerrestre(Envio):
    
    def __init__(self, cliente: str, direccion: str, peso: float, distancia: float, tarifa_combustible: float):
        super().__init__(cliente, direccion, peso, distancia)
        self.tarifa_combustible = tarifa_combustible
        
    def calcular_costo(self) -> float:
        costo_base = self.calcular_costo_base()
        total = costo_base + self.tarifa_combustible
        return total