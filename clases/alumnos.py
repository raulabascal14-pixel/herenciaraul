#referenciar la clase
from clases.personas import Persona

class Alumno(Persona):
    def __init__(self):
        super().__init__()
        self.cuenta = ""
        
        
    def leerdatosalumno(self):
        self.cuenta = input("Dame el número de cuenta: ")
        
    def mostrardatosalumno(self):
        print(self.cuenta)
        