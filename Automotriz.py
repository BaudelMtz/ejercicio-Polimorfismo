#crear clase
class Vehiculo:
    #establecer constructor
    def _init_(self, marca, consumo_km):
        #atributos
        self.marca = marca
        self.consumo_km = consumo_km
    #metodo mostrar informacion

    def mostrar_informacion(self):
        print(f'Marca vehiculo: {self.marca}')

    #crear un metodo que permita calcular el costo del viaje
    def calcular_costo_viaje(self, distancia, costo):
        pass

#crear una clase derivada
class Automovil(Vehiculo):
    #haremos un llamado al metodo que calcula
    def calcular_costo_viaje(self, distancia, costo):
        litros = distancia * self.consumo_km
        return litros * costo


class Motocicleta(Vehiculo):
    #haremos llamado al metodo para calcular el costo de viaje
    def calcular_costo_viaje(self, distancia, costo):
        litros = distancia * self.consumo_km
        return litros * costo

#crear una clase derivada
class Camion(Vehiculo):
    #marca, consumo_km, costo_extra
    def _init_(self, marca, consumo_km, costo_extra):
        super()._init_(marca, consumo_km)
        self.costo_extra = costo_extra
        #Utilizar metodo para calcular costo del viaje

    def calcular_costo_viaje(self, distancia, costo):
        litros = distancia * self.consumo_km
        costo_base = litros * costo
        return costo_base + self.costo_extra

#Funcion que hace uso del polimorfismo
def calcular_costo(vehiculo, distancia, costo):
   #iterar sobre la lista del object
   for v in vehiculo:
       v.mostrar_informacion()
       costo = v.calcular_costo_viaje(distancia, costo)
       #mostrar el costo por cada uno de los objetos
       print(f'El costo del viaje: ${costo}')

lista_vehiculos = [
    Automovil('Aveo', 0.10),
    Motocicleta('Yamaha', 0.04),
    Camion('Scania', 0.35, 150)
]

#invocamos
calcular_costo(lista_vehiculos, 100, 23.65)