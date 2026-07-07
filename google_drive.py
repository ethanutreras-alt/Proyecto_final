from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

import os


def conectar_drive():

    gauth = GoogleAuth()

    gauth.LoadClientConfigFile(
        "client_secret.json"
    )

    gauth.LocalWebserverAuth()

    drive = GoogleDrive(gauth)

    return drive


def subir_archivo_drive(ruta_archivo):

    try:

        drive = conectar_drive()

        CARPETA_ID = "1L0CfW2G6bJZzlsThs2m-JQVmvVSxuNyL"

        archivo = drive.CreateFile({
            "title": os.path.basename(ruta_archivo),
            "parents": [{"id": CARPETA_ID}]
        })

        archivo.SetContentFile(ruta_archivo)

        archivo.Upload()

        print("Archivo subido correctamente a la carpeta")

        return True

    except Exception as error:

        print("ERROR DRIVE:")
        print(error)

        return False