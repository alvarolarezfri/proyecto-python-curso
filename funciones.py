import sqlite3
from colorama import Fore, Style, init
init(autoreset=True)

# ==========================================================
# CONEXIÓN A LA BASE DE DATOS
# ==========================================================
def conectar():
    return sqlite3.connect("inventario.db")


# ==========================================================
# CREAR TABLA Y CARGAR PRODUCTOS INICIALES
# ==========================================================
def crear_tabla_y_cargar_inicial():
    conexion = conectar()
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

    cursor.execute("SELECT COUNT(*) FROM productos")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        productos_iniciales = [
            ("Agua Mineral", "Sin gas", 100, 800, "Bebida"),
            ("Coca-Cola", "Gaseosa", 250, 1500, "Bebida"),
            ("Fanta", "Gaseosa", 200, 1400, "Bebida"),
            ("Jugo de Naranja", "Natural", 80, 1800, "Bebida"),
            ("Cerveza", "Alcohol", 300, 2200, "Bebida"),
        ]

        cursor.executemany("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, productos_iniciales)

        conexion.commit()

    conexion.close()


# ==========================================================
# VALIDACIONES
# ==========================================================
def validar_numero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print(Fore.RED + "❌ Debe ingresar un número válido.")


def validar_float(mensaje):
    while True:
        valor = input(mensaje).replace(",", ".").strip()
        try:
            return float(valor)
        except ValueError:
            print(Fore.RED + "❌ Ingrese un número real válido.")


# ==========================================================
# AGREGAR PRODUCTO
# ==========================================================
def agregar_producto():
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        print(Fore.CYAN + "\n--- Agregar Producto ---")

        nombre = input("Nombre: ").strip()
        descripcion = input("Descripción: ").strip()
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        categoria = input("Categoría: ").strip()

        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        print(Fore.GREEN + "✔ Producto agregado correctamente.")

    except Exception as e:
        conexion.rollback()
        print(Fore.RED + f"❌ Error al agregar producto: {e}")

    finally:
        conexion.close()



# ==========================================================
# VER PRODUCTOS (EN TABLA)
# ==========================================================
def ver_productos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conexion.close()

    if len(productos) == 0:
        print(Fore.YELLOW + "No hay productos cargados.")
        return

    print(Fore.CYAN + "\nID   | NOMBRE          | DESCRIPCIÓN    | CANT | PRECIO   | CATEGORÍA")
    print(Fore.CYAN + "-" * 70)

    for p in productos:
        print(f"{str(p[0]).ljust(4)} | {p[1].ljust(15)} | {p[2].ljust(14)} | "
              f"{str(p[3]).ljust(4)} | ${str(p[4]).ljust(7)} | {p[5]}")

    print(Fore.CYAN + "-" * 70)


# ==========================================================
# BUSCAR PRODUCTO POR ID
# ==========================================================
def buscar_producto_por_id():
    print(Fore.CYAN + "\n=== BUSCAR PRODUCTO POR ID ===")
    id_buscar = validar_numero("Ingrese el ID del producto: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?", (id_buscar,))
    producto = cursor.fetchone()
    conexion.close()

    if producto:
        print(Fore.GREEN + f"\nProducto encontrado:")
        print(f"ID: {producto[0]}")
        print(f"Nombre: {producto[1]}")
        print(f"Descripción: {producto[2]}")
        print(f"Cantidad: {producto[3]}")
        print(f"Precio: ${producto[4]}")
        print(f"Categoría: {producto[5]}")
    else:
        print(Fore.RED + "❌ No existe un producto con ese ID.")


# ==========================================================
# ACTUALIZAR PRODUCTO
# ==========================================================
def actualizar_producto():
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        ver_productos()
        print(Fore.CYAN + "\n--- Actualizar Producto ---")
        id_prod = int(input("Ingrese el ID del producto a actualizar: "))

        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        producto = cursor.fetchone()

        if not producto:
            print(Fore.RED + "❌ No existe un producto con ese ID.")
            return

        print(Fore.YELLOW + f"Editando: {producto[1]}")

        nuevo_nombre = input("Nuevo nombre (Enter para dejar igual): ").strip()
        nuevo_desc = input("Nueva descripción (Enter para dejar igual): ").strip()
        nueva_cant = input("Nueva cantidad (Enter para dejar igual): ").strip()
        nuevo_precio = input("Nuevo precio (Enter para dejar igual): ").strip()
        nueva_categ = input("Nueva categoría (Enter para dejar igual): ").strip()

        cursor.execute("""
            UPDATE productos 
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?
        """, (
            nuevo_nombre or producto[1],
            nuevo_desc or producto[2],
            int(nueva_cant) if nueva_cant else producto[3],
            float(nuevo_precio) if nuevo_precio else producto[4],
            nueva_categ or producto[5],
            id_prod
        ))

        conexion.commit()
        print(Fore.GREEN + "✔ Producto actualizado correctamente.")

    except Exception as e:
        conexion.rollback()
        print(Fore.RED + f"❌ Error al actualizar producto: {e}")

    finally:
        conexion.close()


# ==========================================================
# ELIMINAR PRODUCTO POR ID
# ==========================================================
def eliminar_producto():
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        ver_productos()
        print(Fore.CYAN + "\n--- Eliminar Producto ---")
        id_prod = int(input("Ingrese el ID del producto a eliminar: "))

        cursor.execute("SELECT nombre FROM productos WHERE id = ?", (id_prod,))
        producto = cursor.fetchone()

        if not producto:
            print(Fore.RED + "❌ No existe un producto con ese ID.")
            return

        confirm = input(Fore.YELLOW + f"¿Seguro que desea eliminar '{producto[0]}'? (s/n): ").strip().lower()
        if confirm != "s":
            print(Fore.YELLOW + "Operación cancelada.")
            return

        cursor.execute("DELETE FROM productos WHERE id = ?", (id_prod,))
        conexion.commit()
        print(Fore.GREEN + "✔ Producto eliminado correctamente.")

    except Exception as e:
        conexion.rollback()
        print(Fore.RED + f"❌ Error al eliminar producto: {e}")

    finally:
        conexion.close()

# ==========================================================
# REPORTE DE PRODUCTOS CON POCA CANTIDAD
# ==========================================================
def reporte_bajo_stock():
    limite = validar_numero("Mostrar productos con cantidad menor o igual a: ")

    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
    productos = cursor.fetchall()
    conexion.close()

    if not productos:
        print(Fore.YELLOW + "No hay productos con cantidad menor o igual al límite.")
        return

    print(Fore.CYAN + "\nPRODUCTOS CON BAJO STOCK")
    print(Fore.CYAN + "-" * 70)

    for p in productos:
        print(f"ID: {p[0]} | {p[1]} | Cantidad: {p[3]} | Precio: ${p[4]} | Categoría: {p[5]}")

    print(Fore.CYAN + "-" * 70)
