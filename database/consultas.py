# database/consultas.py
from database.conexion import conectar

def insertar_cliente(nombre, edad, sexo, fecha_nacimiento):
    conexion = conectar()
    if conexion is None:
        return False
        
    try:
        cursor = conexion.cursor()
        
        # Parámetros en el mismo orden que pide el procedimiento almacenado
        valores = (nombre, edad, sexo, fecha_nacimiento)
        
        # Llamamos al procedimiento almacenado
        cursor.callproc('sp_insertar_cliente', valores)
        
        conexion.commit()
        return True
        
    except Exception as e:
        print(f"Error en BD: {e}")
        return False
        
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()