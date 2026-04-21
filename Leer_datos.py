#Leer datos

datos = []
try:
    with open ("Reportes de Consulta API/consulta.txt","r", encoding = "utf-8") as archivo:
        for linea in archivo:
            partes = linea.strip().split(",")
            terremoto = {
            "magnitud": float(partes[0]),
            "lugar" : partes[1],
            "fecha": partes[2],
            "profundidad" : float(partes[3])

         }

        datos.append(terremoto)


 except=
     print("No se pudo leer el archivo")

    return datos

