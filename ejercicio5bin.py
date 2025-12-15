def copiar_archivo_binario(origen, destino):
    try:
        with open(origen, "rb") as f_origen:
            datos = f_origen.read()

        with open(destino, "wb") as f_destino:
            f_destino.write(datos)

        print("Copia binaria completada.")
    except FileNotFoundError:
        print("Error: El archivo de origen no existe.")
    except PermissionError:
        print("Error: No tienes permisos para leer o escribir el archivo.")
    except Exception as e:
        print("Error inesperado:", e)


if __name__ == "__main__":
    origen = input("Ruta del archivo BINARIO ORIGEN: ").strip()
    destino = input("Ruta del archivo BINARIO DESTINO: ").strip()
    copiar_archivo_binario(origen, destino)