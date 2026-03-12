from entidades.envio import Envio

class EnvioAereo(Envio):
    
    def __init__(self,cliente: str, direccion: str, peso: float, distancia: float, impuesto_envio_aereo: float, tarifa_vuelo: float):
        super().__init__(cliente, direccion, peso, distancia)
        self.impuesto_envio_aereo = impuesto_envio_aereo
        self.tarifua_vuelo = tarifa_vuelo
        
    def calcular_costo_aereo(self) -> float:
        costo_base = self.calcular_costo_base()
        total = (self.tarifua_vuelo * self.impuesto_envio_aereo) + costo_base
        return total