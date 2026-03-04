#Referencia de la clase
from clases.alumnos import Alumno
from clases.profesores import Profesor


def menu_principal():
    
    while True:
        print("****Menú Principal*****")
        print("1. Herencia Simple")
        print("2. Herencia Múltiple")
        print("3 Salir de la aplicación")
        op = int(input("Ingresa la opción deseada: "))
        
        match(op):
            case 1:
                alumno = Alumno()
                alumno.leerdatospersona()
                alumno.leerdatosalumno()
                alumno.mostrardatospersona()
                alumno.mostrardatosalumno()
               
                prof = Profesor()
                prof.leerdatosprofesor()
                prof.mostrardatosprofesor()
                
            case 2:
                pass
            
            case 3:
                print("Hasta Luego")
                break
            
            case _:
                print("Ingresa una opción correcta: ")
                