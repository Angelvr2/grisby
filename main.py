from entidades.envio_terrestre import EnvioTerrestre
from entidades.envio_aereo import EnvioAereo


#ESTE ES UN CAMBIO DE TRABAJO COLABORATIVO XDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD
try:
    #hardcode
    print("Ingresa el nombre del cliente")
    nombre = input()

    print("Ingresa la direccion del cliente")
    direccion = input()

    print("Ingresa el peso del paquete")
    peso = float(input())

    print("Ingresa la distancia del envio")
    distancia = float(input())

    print("Ingresa la tarifa del combustible")
    tarifa_combustible = float(input())

    et = EnvioTerrestre(nombre, 
                        direccion,
                        peso,
                        distancia,
                        tarifa_combustible)

    total = et.calcular_costo()
    print(total)
    
except ValueError:
    print("El valor debe ser un numero decimal")
except ZeroDivisionError:
    #Aqui no aplica en este codigo, es un ejemplo
    print("No es posible dividir entre cero")