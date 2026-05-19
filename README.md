# 🍾 Gestor de Inventario - Tienda de Bebidas

¡Bienvenido/a! Este es mi **Trabajo Final Integrador** para el curso de Python. Consiste en una aplicación de consola diseñada para administrar el stock y control de productos en una tienda de bebidas de forma eficiente y persistente.

La aplicación cuenta con una interfaz colorida e interactiva en la terminal y está estructurada de manera modular para facilitar su mantenimiento.

---

## 🚀 Características principales (CRUD)

El sistema permite gestionar el ciclo completo de los productos conectados a una base de datos real a través de las siguientes funciones:

1. **Registrar producto:** Permite añadir nuevas bebidas al sistema ingresando nombre, descripción, cantidad, precio y categoría.
2. **Ver productos:** Muestra el listado completo de las bebidas disponibles en formato de tabla alineada dentro de la consola.
3. **Buscar producto:** Localiza de forma rápida una bebida específica utilizando su ID único y muestra su ficha detallada.
4. **Actualizar producto:** Modifica los datos existentes de un artículo. Si se presiona `Enter` en un campo, el sistema inteligentemente conserva el valor anterior sin alterarlo.
5. **Eliminar producto:** Remueve productos del inventario mediante su ID, solicitando una confirmación de seguridad `(s/n)` antes de proceder.
6. **Reporte de bajo stock:** Alerta dinámica que solicita un límite numérico y filtra aquellos productos que se encuentran igual o por debajo de dicha cantidad para gestionar reposiciones.

---

## 🛠️ Tecnologías y Librerías utilizadas

* **Python 3.x:** Lenguaje base para el desarrollo de la lógica de negocio.
* **SQLite3:** Motor de base de datos relacional integrado de forma local (`inventario.db`) para garantizar la persistencia de los datos. Incluye manejo de transacciones (`commit` y `rollback`) ante fallos.
* **Colorama:** Utilizada para estilizar la interfaz de la terminal con colores (Mensajes de éxito en verde, errores en rojo, menús en cian y advertencias en amarillo).

---

## 📂 Estructura del Proyecto

* `main.py`: Archivo principal que arranca la aplicación y contiene el menú interactivo con la lógica estructurada mediante `match-case`.
* `funciones.py`: Módulo que contiene toda la lógica de negocio, consultas SQL, validaciones de tipos de datos (`int` y `float`) y conexiones a la base de datos.
* `README.md`: Este archivo de documentación técnica del proyecto.

---

## 💻 Cómo ejecutar la aplicación

### Prerrequisitos
Para ver los colores correctamente en la terminal, necesitas instalar la librería `colorama`. Podés hacerlo ejecutando el siguiente comando en tu consola:

```bash
pip install colorama

Ejecución
Una vez instalada la dependencia, abre la terminal dentro de la carpeta del proyecto y ejecuta:

Bash
python main.py

💡 Nota histórica de inicialización: La primera vez que el programa se ejecuta, el sistema crea automáticamente la base de datos y la tabla de productos, precargando de forma automática 5 bebidas iniciales (Agua Mineral, Coca-Cola, Fanta, Jugo de Naranja y Cerveza) para que el sistema no inicie vacío.