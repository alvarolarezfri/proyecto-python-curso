from colorama import Fore, init
import funciones
init(autoreset=True)

# Asegura que la tabla y los datos iniciales existan
funciones.crear_tabla_y_cargar_inicial()

def mostrar_menu():
    print(Fore.CYAN + "\n===== MENÚ PRINCIPAL =====")
    print("1. Registrar producto")
    print("2. Ver productos")
    print("3. Buscar producto por ID")
    print("4. Actualizar producto")
    print("5. Eliminar producto por ID")
    print("6. Reporte bajo stock")
    print("7. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        match opcion:
            case "1":
                funciones.agregar_producto()
            case "2":
                funciones.ver_productos()
            case "3":
                funciones.buscar_producto_por_id()
            case "4":
                funciones.actualizar_producto()
            case "5":
                funciones.eliminar_producto()
            case "6":
                funciones.reporte_bajo_stock()
            case "7":
                print(Fore.GREEN + "Saliendo del sistema…")
                break
            case _:
                print(Fore.RED + "❌ Opción no válida")

if __name__ == "__main__":
    main()
