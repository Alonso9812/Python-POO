
class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self._titular = titular
        self.numero_cuenta = numero_cuenta
        self._saldo = saldo

    def depositar(self):
        cantidad = float(input("Ingrese la cantidad a depositar: "))
        if cantidad > 0:
            self._saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo {self._saldo}")

    def retirar(self):
        cantidad = float(input("Ingrese la cantidad a retirar: "))
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo {self._saldo}")
        else:
            print("Fondos insuficientes o cantidad inválida.")

    def consultar_saldo(self):
        print(f"Saldo actual: {self._saldo}")

    def mostrar_titulares(self):
        print(f"Titular: {self._titular}")

    def cambiar_titular(self):
        nuevo_titular = input("Ingrese el nuevo titular: ")
        self.titular = nuevo_titular

    #def get_titular(self):
     #   return self._titular

    #def set_titular(self, nuevo_titular):
     #   self._titular = nuevo_titular
     #   print(f"Titular cambiado a: {self._titular}")

    @property
    def titular(self):
         return self._titular

    @titular.setter
    def titular(self, nuevo_titular):
        self._titular = nuevo_titular
        print(f"Titular cambiado a: {self._titular}")
    

user1 = CuentaBancaria("Juan Pérez", "123456789", 1000)
user2 = CuentaBancaria("María López", "987654321", 500)
user3 = CuentaBancaria("Pedro Gómez", "456789123", 2000)
user4 = CuentaBancaria("Ana Torres", "321654987", 1500)

user1.titular = "Jordi López"
print(f"Nombre: {user1.titular}")


while True:
    print("\n--- Sistema de cuenta bancaria ---")
    print("1. Mostrar titulares")
    print("2. Consultar saldo")
    print("3. Depositar")
    print("4. Retirar")
    print("5. Cambiar titular")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        user1.mostrar_titulares()
        user2.mostrar_titulares()
        user3.mostrar_titulares()
        user4.mostrar_titulares()
    elif opcion == "2":
        user1.consultar_saldo()
    elif opcion == "3":
        user1.depositar()
    elif opcion == "4":
        user1.retirar()
    elif opcion == "5":
        user1.cambiar_titular()
    elif opcion == "6":
        print("Gracias por usar el sistema.")
        break
    else:
        print("Opción inválida. Intente nuevamente.")




