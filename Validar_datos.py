#Validar datos

while True:

    try:
        valor = float(input(mensaje))

        return valor  


    except:

        print("Ingresar numero valido")
