#referenciar la clase
from clases.personas import Persona

class Profesor(Persona):
    def __init__(self):
        super().__init__()
        self.clave = ""
        
        
    def leerdatosprofesor(self):
        self.clave = input("Dame el número de cuenta: ")
        
    def mostrardatosprofesor(self):
        print(self.clave)