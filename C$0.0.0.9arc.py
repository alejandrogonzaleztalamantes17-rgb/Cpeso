import math
import random
import time
import os
import datetime

print("C$ 0.0.0.9™ - Programzz")

while True:
    entrada = input(">")

    if entrada.startswith('printsc "'):
        inicio = entrada.find('"') + 1   # posición después de la primera comilla
        fin = entrada.rfind('"')         # posición de la última comilla
        print(entrada[inicio:fin])

    elif entrada.startswith("math.suma"):
        a = int(input("insert number 1:"))
        b = int(input("insert nummber 2:"))
        result = a + b
        print(result)

    elif entrada.startswith("math.resta"):
        c = int(input("insert number 1:"))
        d = int(input("insert number 2:"))
        resultr = c - d
        print(resultr)

    elif entrada.startswith("repeat "):
        partes = entrada.split(" ", 2)      # divide en ["repeat", cantidad, texto completo]
        cantidad = int(partes[1])           # convierte la cantidad a número
        texto = partes[2].strip('"')        # quita comillas si existen
        for _ in range(cantidad):
            print(texto)

    elif entrada.startswith("math.raiz.cuadrada"):
        e = int(input("insert number:"))
        resultrc = math.sqrt(e)
        print(resultrc)

    elif entrada.startswith("math.potencia"):
        f = int(input("insert base number:"))
        g = int(input("insert repeat number:"))
        resultp = f ** g
        print(resultp)

    elif entrada.startswith("math.multiplicacion"):
        h = int(input("insert number 1:"))
        i = int(input("insert number 2:"))
        resultm = h * i
        print(resultm)

    elif entrada.startswith("math.division"):
        j = int(input("insert number 1:"))
        k = int(input("insert number 2:"))
        resultd = j / k
        print(resultd)

    elif entrada.startswith("clear"):
        os.system("cls" if os.name == "nt" else "clear")

    elif entrada.startswith("exitbreak"):
        print("Loading...")
        break

    elif entrada.startswith("randomnumber"):
        print(random.randint(1, 100))

    elif entrada.startswith("show.date"):
        ahora = datetime.datetime.now()
        print(f"Fecha: {ahora.day}/{ahora.month}/{ahora.year}")
        print(f"Hora: {ahora.hour}:{ahora.minute}:{ahora.second}")

    elif entrada.startswith("info"):
        print("Version:0.0.0.9")
        print("Created by:Programzz")
        print("Principal Producter:Alejandro Gonzalez Talamantes")

    elif entrada == "all.versions":
        print("0.0.0.9")
        print("0.0.0.8")
        print("0.0.0.7")
        print("0.0.0.6")
        print("0.0.0.5")
        print("ALPHA")
        print("0.0.0.3")
        print("0.0.0.2")
        print("0.0.0.1")
        print("Beta")
        print("17P")

    elif entrada == "coin":
        print("Puede ser aguila y numero")
        coinresult = random.choice(["Aguila", "Numero"])
        print("la moneda cayo en", coinresult)
    elif entrada == "credits":
        print("creado por:Alejandro Gonzalez Talamantes")
        print("Editado y escrito por:Programzz")
        print("tambien de:ERQU Entertainment")
        print("Gracias por probar C$")
        print("Directado por:Alejandro Gonzalez talamantes")
        print("Lanzado el:4 De Febrero de 2026")
        print("primera version:17P")
        print("Nueva pagina")
        print("Lower()")
    else:
        print("Error:not founded in system CMDS, the error part is:", entrada)