class Persona(object):
    def __init__(self):
        self.nombre = ""
        self.apellidos = ""
        
        
    def leerdatospersona(self):
        self.nombre = input("Dame el nombre de la persona: ")
        self.apellidos = input("Dame el apellido de la persona: ")
        
        
    def mostrardatospersona(self):
        print(self.nombre,self.apellidos)
    