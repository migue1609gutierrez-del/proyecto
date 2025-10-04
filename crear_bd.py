import sqlite3  # Importa el módulo para trabajar con bases de datos SQLite

# Conecta (o crea) la base de datos llamada talleres.db
conn = sqlite3.connect("talleres.db")
cursor = conn.cursor()  # Crea un cursor para ejecutar comandos SQL

# Crea la tabla 'talleres' si no existe
cursor.execute("""
CREATE TABLE IF NOT EXISTS talleres (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- ID único por taller
    nombre TEXT NOT NULL,                  -- Nombre del taller
    servicio TEXT NOT NULL,                -- Tipo de servicio que ofrece
    direccion TEXT NOT NULL,               -- Dirección del taller
    telefono TEXT NOT NULL                 -- Teléfono de contacto
)
""")

# Lista de talleres de ejemplo para insertar
talleres = [
    ("Taller El Rayo", "frenos", "Av. Bolívar 123", "0412-1234567"),
    
    ("AutoFix", "luces", "Calle Luna 45", "0414-7654321"),
    
    ("MotoPower", "motor", "Av. Libertador 89", "0424-9876543"),
    
    ("Pintura Express", "frenos", "Calle Sol 22", "0416-1122334"),
    
    ("truecars", "frenos", "Av. Casanova' 45", "0414-7654321"),

    ("MotorSports", "luces", "Av. centeno", "0424-9876543"),
    
    ("Taller Batptista", "motor", "Calle Sol 22", "0416-1122334"),
    
    ("CarsMotors", "luces", "Av. Plaza 221", "0416-5566778")
]


# Inserta los datos en la tabla
cursor.executemany("INSERT INTO talleres (nombre, servicio, direccion, telefono) VALUES (?, ?, ?, ?)", talleres)

# Guarda los cambios y cierra la conexión
conn.commit()
conn.close()
print("Base de datos de talleres creada con éxito.")
