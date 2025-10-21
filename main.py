#HECHO POR: MONICA BRICEÑO 

#El siguiente programa en Python lee un archivo de texto
#cuyo nombre se pasa como argumento desde la línea de comandos
#y muestra su contenido en la consola, enumerando cada línea.

#Librerias
import os
import sys

# Limpia pantalla según el sistema operativo.
os.system('cls' if os.name == 'nt' else 'clear')

# Verifica si se pasó un argumento
if len(sys.argv) < 2: #esta linea len(...) devuelve la longitud de la lista sys.argv y si es menor a 2 singifica que solo paso 1 argumento
    print("Error: No se pasó ningún archivo como argumento. El programa se cerrará.")
    sys.exit(1)
else:
    archivo = sys.argv[1] #si no, significa que si paso otro argumento y lo asigna a la variable archivo

print(f"*Lectura del archivo {archivo}...: \n") 
try: #el try intenta ejecutar el bloque de codigo y si hay un error lo maneja con except
    with open(archivo, 'r', encoding="utf-8") as file: #abre el archivo en modo lectura y en español
        # Imprimir todo el contenido del archivo línea por línea
        for numero, line in enumerate(file, start=1):  #aqui empiezo a enumerar cada linea y empiezo en 1
            print(f"{numero} {line}", end="") 

except FileNotFoundError: #si el archivo no existe, maneja el error mostrando este mensaje
    print(f"Error: El archivo '{archivo}' no existe.") 
except Exception as e: #maneja otro tipo de error
    print(f"Se produjo un error: {e}") 
