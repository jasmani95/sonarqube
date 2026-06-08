import os
import hashlib
import sqlite3
from fastapi import FastAPI

app = FastAPI()

# ❌ MAL: Contraseña expuesta en texto plano (Hardcoded Secret)
DB_PASSWORD = "SuperSecretPassword123!" 

@app.get("/")
def read_root():
    return {"message": "API para pruebas de SonarQube"}

# ❌ MAL: Vulnerabilidad de Inyección SQL (Falta de sanitización)
@app.get("/users/{user_id}")
def get_user(user_id: str):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    # SonarQube detectará que concatenar variables en SQL es peligroso
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    return {"user": user}

# ❌ MAL: Uso de algoritmo criptográfico obsoleto e inseguro (MD5)
@app.post("/hash")
def create_hash(password: str):
    # MD5 no es seguro para contraseñas
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    return {"hash": hashed_password}

# ❌ MAL: Código muerto/inutilizado y variables sin usar
def funcion_inutil():
    # Variable asignada pero nunca usada
    variable_fantasma = 42 
    return None
    # Todo lo que esté abajo es código inalcanzable (Unreachable code)
    print("Esto nunca se ejecutará") 

# ❌ MAL: Revelación de información sensible en producción
@app.get("/debug")
def debug_info():
    # Retornar todas las variables de entorno expone credenciales del sistema
    return dict(os.environ)
