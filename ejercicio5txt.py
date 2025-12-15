def copiar_archivo_texto(origen, destino):
    try:
        with open(origen, "r", encoding="utf-8") as f_origen:
            contenido = f_origen.read()

        with open(destino, "w", encoding="utf-8") as f_destino:
            f_destino.write(contenido)

        print("Copia de texto completada.")
    except FileNotFoundError:
        print("Error: El archivo de origen no existe.")
    except PermissionError:
        print("Error: No tienes permisos para leer o escribir el archivo.")
    except Exception as e:
        print("Error inesperado:", e)


if __name__ == "__main__":
    origen = input("Ruta del archivo de texto ORIGEN: ").strip()
    destino = input("Ruta del archivo de texto DESTINO: ").strip()
    copiar_archivo_texto(origen, destino)