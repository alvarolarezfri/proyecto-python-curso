import sqlite3

conexion = sqlite3.connect("inventario.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    cantidad INTEGER NOT NULL,
    precio REAL NOT NULL,
    categoria TEXT
)
""")

productos_iniciales = [
    ("Agua Mineral", "Sin gas", 100, 800, "Bebida"),
    ("Coca-Cola", "Gaseosa", 250, 1500, "Bebida"),
    ("Fanta", "Gaseosa", 200, 1400, "Bebida"),
    ("Jugo de Naranja", "Natural", 80, 1800, "Bebida"),
    ("Cerveza", "Alcohol", 300, 2200, "Bebida")
]

# Insertar solo si la tabla está vacía (protección si ejecutás varias veces)
cursor.execute("SELECT COUNT(*) FROM productos")
if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
    VALUES (?, ?, ?, ?, ?)
    """, productos_iniciales)
    conexion.commit()
    print("Productos iniciales insertados.")
else:
    print("La tabla ya contiene datos; no se insertaron duplicados.")

conexion.close()
print("Base de datos 'inventario.db' creada/actualizada correctamente.")
