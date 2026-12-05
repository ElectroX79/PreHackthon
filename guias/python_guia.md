# Python

Esta guía se basará en lo que sabemos de C++ en PRO1 para ir más rápidos y al grano.

> **Recuerdo** que esto es en base lo que se aprendió en PRO1, nada más nada menos.
> Faltaría explicar clases, dictionarios y algunos temas, que no tenéis por qué saberlo
> ahora mismo (excepto clases, pero esto ya lo iremos viendo).

## 1. Diferencias entre ambos lenguajes (C++ VS Python)

### Tipos de variables

En C++:

```cpp
int x = 10;
float y = 10.0;
char z = 'a';
std::string st = "hola";
std::vector<int> vec = {1, 2, 3, 4, 5};
```

El equivalente en Python:

```python
x: int = 10
# O simplemente x = 10. El ": int" es totalmente opcional y no afecta al funcionamiento.

y: float = 10.0
z: str = 'a'
st: str = "hola"
vec = [1, 2, 3, 4, 5]
```

**Importante:**
- Python tiene tipado dinámico: no necesitas declarar el tipo de una variable.
- Las anotaciones (`: int`, `: str`, etc.) son opcionales y sirven principalmente como información para el programador y herramientas de análisis.
- No existe una distinción entre `char` y `string`: ambos son `str`.
- Las listas (`list`) son el equivalente más cercano a `std::vector`.

### Imprimir por pantalla

En C++:

```cpp
std::cout << "Hola " << x << std::endl;
```

En Python:

```python
print("Hola", x)
```

### Condicionales

En C++:

```cpp
if (x > 10) {
    std::cout << "Mayor";
} else if (x == 10) {
    std::cout << "Igual";
} else {
    std::cout << "Menor";
}
```

En Python:

```python
if x > 10:
    print("Mayor")
elif x == 10:
    print("Igual")
else:
    print("Menor")
```

**Diferencias importantes:**
- Python utiliza `elif` en lugar de `else if`.
- No se utilizan llaves `{}` para delimitar bloques, sino indentación (normalmente 4 espacios).
- Los dos puntos `:` son obligatorios después de `if`, `elif` y `else`.

### Bucles

**Bucle for**

En C++:

```cpp
for (int i = 0; i < 5; i++) {
    std::cout << i << std::endl;
}
```

En Python:

```python
for i in range(5):
    print(i)
```

`range(5)` genera los números desde 0 hasta 4 (el límite superior no se incluye).

También puedes recorrer directamente una lista:

```python
vec = [1, 2, 3, 4, 5]

for num in vec:
    print(num)
```

**Bucle while**

En C++:

```cpp
while (x < 10) {
    x++;
}
```

En Python:

```python
while x < 10:
    x += 1
```

### Funciones

En C++:

```cpp
int suma(int a, int b) {
    return a + b;
}
```

En Python:

```python
def suma(a: int, b: int) -> int:
    return a + b
```

- Se utiliza `def` para declarar una función.
- `-> int` indica el tipo de retorno, pero es opcional.
- No necesitas declarar los tipos de los parámetros.

### Listas (std::vector)

En Python, las listas son muy versátiles:

```python
vec = [1, 2, 3, 4, 5]

# Añadir un elemento
vec.append(6)

# Acceder a un elemento
print(vec[0])  # 1

# Eliminar un elemento por valor
vec.remove(3)

# Eliminar un elemento por índice
vec.pop(0)

# Longitud de la lista
print(len(vec))
```


## 2. Algunas particularidades de Python

### Importar librerías

En C++:

```cpp
#include <iostream>
#include <vector>
```

En Python:

```python
import os
import math
```

También puedes importar elementos concretos:

```python
from math import sqrt

print(sqrt(25))
```

### None

El equivalente más cercano a `nullptr` o `null` es `None`.

```python
x = None

if x is None:
    print("No hay valor")
```

### Tuplas

Son similares a las listas, pero no se pueden modificar después de crearlas.

```python
coordenadas = (10, 20)

print(coordenadas[0])
```



## 3. Tabla resumen

| C++ | Python |
|---|---|
| `int` | `int` |
| `float` | `float` |
| `char` | `str` |
| `std::string` | `str` |
| `std::vector` | `list` |
| `std::cout` | `print()` |
| `nullptr` | `None` |
| `else if` | `elif` |
| `#include` | `import` |
| `for (int i...)` | `for i in range(...)` |
| `std::vector.size()` | `len(lista)` |
| `push_back()` | `append()` |