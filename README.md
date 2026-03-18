# Proyecto integrador Catálogo de productos
Explicación del proyecto integrador de la unidad 2. 

A continuación se explicará el paso a paso de cómo funciona el código en flet sobre un Catálogo de productos.

La aplicación fue desarrollada utilizando el framework Flet, el cual permite crear interfaces gráficas interactivas con Python. El programa muestra un catálogo de productos tecnológicos en forma de tarjetas y permite a los usuarios agregar productos al carrito.


## 1. Importación de librerías

Al inicio del programa se importan las librerías necesarias:

```bash
import flet as ft
from product_card import ProductCard
```

* **`flet`** se utiliza para construir la interfaz gráfica.

* **`ProductCard`** es un componente personalizado creado para representar cada producto del catálogo.

**Explicación de la Herencia**

Para crear el componente personalizado de la aplicación se utilizó el concepto de **herencia de clases** en Python.

La clase **ProductCard** fue creada heredando de la clase **`ft.Container`** de la biblioteca **Flet**. Esto se puede observar en la declaración de la clase:

```python
class ProductCard(ft.Container):
```

La clase `ft.Container` es un componente base de Flet que permite crear elementos visuales en la interfaz gráfica, ya que proporciona propiedades como tamaño, color de fondo, bordes, sombras, contenido y manejo de eventos.

Al heredar de `ft.Container`, la clase `ProductCard` puede utilizar todas las características visuales y funcionalidades que ofrece este componente base. Además, permite agregar nuevos atributos y métodos personalizados, como los botones para **agregar al carrito**, **marcar como favorito**, y los efectos de **hover**.

Gracias a esta herencia, el componente `ProductCard` funciona como una tarjeta visual reutilizable que muestra información de un producto, incluyendo su imagen, nombre, descripción y precio.

En resumen, la herencia permite reutilizar la funcionalidad de `ft.Container` y extenderla para crear un componente más especializado dentro de la aplicación.


## 2. Lista de productos

Se define una lista llamada productos, donde cada elemento es un diccionario que contiene la información de cada producto:

* id

* nombre

* descripción

* precio

* ruta de la imagen

Esta lista funciona como una base de datos simple que la aplicación usa para mostrar los productos.


## 3. Función principal de la aplicación

La función main(page: ft.Page) es el punto de inicio de la aplicación. En ella se configuran propiedades de la página como:

* título

* color de fondo

* espacio interno

* carpeta de recursos (assets)

También se crean variables para manejar el estado de la aplicación:

* carrito → almacena los productos agregados al carrito

* favoritos → almacena los productos marcados como favoritos

**Gestión de Recursos (Assets)**

En la aplicación se utilizó un directorio de recursos locales llamado **assets** para almacenar las imágenes de los productos que se muestran en la interfaz.

El framework **Flet** permite cargar archivos locales como imágenes, íconos u otros recursos siempre que estos se encuentren dentro de una carpeta configurada como directorio de recursos.

En el código principal de la aplicación se configuró esta carpeta utilizando el parámetro `assets_dir`:

```python
page.assets_dir = "assets"
```

Esta instrucción indica al framework que todos los recursos estáticos, como imágenes, se buscarán dentro de la carpeta **assets** del proyecto.

Posteriormente, las imágenes se utilizan dentro del componente personalizado `ProductCard` mediante el control `Image` de Flet:

```python
ft.Image(
    src=f"/{imagen}",
    width=230,
    height=140,
    fit="cover"
)
```

El valor de `src` utiliza la ruta relativa del archivo dentro de la carpeta **assets**. Por ejemplo, si una imagen llamada `laptopgamer.jpg` se encuentra dentro de la carpeta `assets`, Flet podrá cargarla automáticamente usando la ruta:

```
/laptopgamer.jpg
```

Gracias a esta configuración, el framework puede reconocer y mostrar correctamente las imágenes de los productos dentro de la interfaz gráfica.

En resumen, la gestión de recursos se realizó creando una carpeta **assets**, configurándola como directorio de recursos en la aplicación y utilizando rutas relativas para acceder a las imágenes desde los componentes visuales.


## 4. Contadores de carrito y favoritos

Se crean dos elementos de texto que muestran cuántos productos hay en cada lista:

* **`carrito_text`**

* **`favoritos_text`**

Cada vez que el usuario agrega o elimina un producto, estos valores se actualizan.


## 5. Funciones de interacción

Se definieron funciones que permiten interactuar con los productos.

mostrar_mensaje()
Muestra un mensaje emergente en la pantalla usando **`SnackBar`**.

agregar_carrito()

* Agrega el producto a la lista del carrito.

* Actualiza el contador.

* Muestra un mensaje confirmando la acción.

agregar_favorito()

* Agrega o elimina un producto de la lista de favoritos.

* Actualiza el contador correspondiente.


## 6. Creación del encabezado

Se crea un header que contiene:

* El nombre de la tienda

* Una descripción

* Un indicador de favoritos

* Un indicador del carrito

Este encabezado se construye utilizando contenedores, filas y columnas de Flet.


## 7. Creación de tarjetas de productos

El programa recorre la lista de productos utilizando un ciclo **`for`**.

Para cada producto se crea una instancia de la clase ProductCard, enviando:

* nombre

* descripción

* precio

* imagen

Después se conecta el botón Agregar al carrito con la función **`agregar_carrito`**.


## 8. Grid de productos

Todas las tarjetas creadas se guardan en una lista llamada tarjetas.

Posteriormente se muestran en pantalla utilizando un **`Row`** con la propiedad **`wrap=True`**, lo que permite que las tarjetas se acomoden automáticamente como una galería o catálogo.


## 9. Ejecución de la aplicación

Finalmente, el programa ejecuta la aplicación con:

ft.app(target=main, assets_dir="assets")

Esto inicia la aplicación de Flet y utiliza la función **`main`** como punto de entrada.

Además, se especifica que la carpeta assets contiene los recursos como imágenes que se utilizan en el catálogo.


## Conclusión

El programa funciona como un catálogo interactivo de productos. Utiliza un componente personalizado (**`ProductCard`**) para mostrar cada producto y permite al usuario interactuar con la aplicación agregando artículos al carrito o marcándolos como favoritos, mientras la interfaz se actualiza dinámicamente.


## Diagrama de clases
Clase 1: ProductCard

Hereda de Container (Flet).

Atributos:

* width

* border_radius

* padding

* bgcolor

* shadow

* boton_agregar

* favorito

* agregar

* content

Métodos:

* **`__init__(nombre, descripcion, precio, imagen)`**

* **`click_agregar(e)`**

* **`hover(e)`**


Clase 2: main (Aplicación)

Controla toda la aplicación.

Atributos / variables:

* productos

* carrito

* favoritos

* carrito_text

* favoritos_text

Métodos / funciones internas:

* **`mostrar_mensaje()`**

* **`agregar_carrito()`**

* **`agregar_favorito()`**


Relación entre clases

La interacción es así:

* main() crea objetos de ProductCard

* ProductCard ejecuta funciones del main cuando se presiona el botón.

Ejemplo en eñ código:
```bash
card = ProductCard(...)
card.agregar = lambda e, prod=p: agregar_carrito(prod)
```

Esto significa que:

ProductCard → llama a una función del main

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/ed37be5f-11ed-4d01-81fd-ec143e837bdc" />


## RESULTADO
<img width="1260" height="698" alt="image" src="https://github.com/user-attachments/assets/ad1c9b63-ae79-4937-8802-900b497fdfc4" />


## Link de la página web
https://glistening-alpaca-0cdb90.netlify.app/


## Resultado en página web
<img width="1284" height="717" alt="image" src="https://github.com/user-attachments/assets/0e5cc1bc-3766-4dfe-89c0-8bef5518562d" />
