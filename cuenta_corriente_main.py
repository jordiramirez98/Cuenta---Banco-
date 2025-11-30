import random
class cuenta_corriente:
    def __init__(self, nombre_titu: str,saldo: float):
        self.nombre_titu = nombre_titu
        self.saldo = saldo
        self.numero_cuenta = abs(random.randint(10000000,99999999))    
    def set_ingreso(self, ingreso:float):
        if ingreso <=0:
            print ("Como va a meter plata negativa socio")
        else:
            self.saldo += ingreso
            print(f"su saldo es de {self.saldo}")
            
    def set_retiro(self, retiro: float):
        if retiro > self.saldo:
            print("No puede retirar mas de lo que tiene en la cuenta sapo")
        else:
            self.saldo -= retiro
            print(f"su saldo es de {self.saldo}")
            
    def get_consulta(self) -> str:
        return f"El titular de la cuenta es {self.nombre_titu}, su numero de cuenta es {self.numero_cuenta} y su saldo es de {self.saldo}"

    @staticmethod
    def transferencia(titular1,titular2, cantidad:float):
        if cantidad > titular1.saldo:
            print("No puede transferir mas de lo que tiene en la cuenta sapo")
        else:
            titular1.saldo -= cantidad
            titular2.saldo += cantidad
            print(f"Transferencia exitosa de {cantidad} de {titular1.nombre_titu} a {titular2.nombre_titu}")
    def get_datos_cuenta(self) -> str:
        return (f"titular: {self.nombre_titu}\n numero de cuenta {self.numero_cuenta}\n saldo: {self.saldo}")