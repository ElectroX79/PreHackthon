import pandas as pd
from data_base import DatabaseManager

db = DatabaseManager()


if db.connect_database():


    #Para insertar una lista de diccionarios, auqnue en este caso solo hay un diccionario
    nuevo_usuario: dict = {
        "nombre": "Dr. Gregory House",
        "rol": "doctor",
        "mail": "house@princeton.edu"
    }
    creado: list[dict] = db.insert_rows_database("users", nuevo_usuario)
    print("\nINSERTADO")
    print(creado)

    #Para obtener un diccionario por su id
    user_id: str = creado[0]["id"]

    #Obtenemos tabla entera
    filas: list[dict] = db.get_select_database("users")
    print("\nTABLA ACTUAL")
    df = pd.DataFrame(filas)
    print(df)

    #Obtenemos actualizar un dato pasamos el id y el dato a actualizar
    datos_update: dict = {
        "nombre": "Dr. House (Jefe Diagnóstico)"
    }
    actualizado: dict | None = db.update_row_by_id("users", user_id, datos_update)
    print("\nACTUALIZADO")
    print(actualizado)

    #Para eliminar un registro por su id
    print("\nELIMINADO")
    db.delete_row_by_id("users", user_id)