class Envio:
    
    def __init__(self, cliente: str, direccion: str, peso: float, distancia: float):
        self.cliente = cliente
        self.direccion = direccion
        self.peso = peso
        self.distancia = distancia
        
    def calcular_costo_base(self):
        costo = (self.peso * 2) + (self.distancia * .3)
        return costo