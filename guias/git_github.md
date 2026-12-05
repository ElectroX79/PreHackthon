# Trabajar con Git y GitHub 

> Usaremos Git CLI (terminal) y GitHub Web (GitHub Desktop, si lo deseas; es lo mismo).

Git no tiene misterio, es un sistema donde vas subiendo cambios a un repositorio.

Cada vez que haces un cambio en tu proyecto (eliminar, agregar o editar un archivo), se queda marcado en el historial de cambios.

## 1. Trabajar con Git en local

Para añadir un cambio usas estos dos comandos:

```bash
git add .
git commit -m "introducir mensaje"
```

- `git add .` sirve para avisar a Git de que quieres añadir todos los archivos que hay en el directorio actual.
- `git commit -m "introducir mensaje"`: aquí coges todo lo que agregaste con `git add` y actualizas el repositorio.

### Ejemplo: git add + git commit

Tomemos un ejemplo: tenemos este proyecto:

```text
- 8f9a0b1 (HEAD -> main) Feat: Agrega pie de página
- 4c5d6e7 Feat: Crea menú de navegación
- 1a2b3c4 Commit inicial: crea index.html
```

Supongamos que has creado un nuevo archivo `foo.py`, que es un script de Python tuyo. Entonces quieres añadirlo al repositorio.

**Primero, añades el archivo:**

```bash
git add foo.py

# o también

git add .
```

Y tendrás los cambios preparados para hacer commit.

**Luego, haces el commit:**

```bash
git commit -m "Feat: Agregar script foo.py"
```

Entonces el árbol de Git quedaría así:

```text
- 8f9a0b1 (HEAD -> main) Feat: Agregar script foo.py
- rp20m84 Agrega pie de página
- 4c5d6e7 Feat: Crea menú de navegación
- 1a2b3c4 Commit inicial: crea index.html
```

---

## 2. GitHub

Hasta ahora hemos hablado de cambios en local (en tu PC), pero nos interesa subirlos a un servidor remoto, un repositorio con colaboradores.

Podríamos haber elegido muchísimas plataformas (GitLab, Bitbucket...), pero por ahora usaremos **GitHub**, que es la más popular.

### Clonar el repositorio

Primero, para descargar el repositorio colaborativo, harás:

```bash
git clone https://github.com/usuario/nombre_repo

# Básicamente, clonas el enlace del repositorio que te interesa.
```

### Actualizar cambios de tus compañeros

Si ya hiciste ese paso anterior, en cada nueva sesión, para actualizar los cambios de tus compañeros, harás:

```bash
git pull
```

### Trabajar con ramas (branches)

Una vez clonado el repositorio, es importante que trabajes en una rama alterna, **NUNCA en `main`** (excepto si eres una persona o en algunos casos especiales).

Entonces, para crear una rama alterna o bien usar una que ya existe, haces:

```bash
git checkout main

# Para crear una rama nueva
git checkout -b nueva_rama

# Para cambiar a una rama existente (por ejemplo, develop, que es la que usaremos aquí)
git checkout rama_existente
```

Y en esta rama trabajas, sigues el flujo normal de Git.

### Subir tus cambios a GitHub

Cuando hayas creado tus cambios y hayas seguido los pasos de Git anteriores, procederás a subirlos a la nube siguiendo estos pasos:

```bash
# Si la rama ya existe en la nube (importante: en la nube, no en tu ordenador)
git push origin rama_actual

# Si no existe aún, créala
git push origin -u rama_actual
```

---

> **IMPORTANTE:** En algunos casos, puedes llegar a tener problemas, conflictos y que pasen cosas raras en Git o GitHub, o bien tener dudas de una acción concreta. Ante la duda, pregunta a un compañero tuyo o busca por internet, porque Git tiene sus peculiaridades, que solo se aprenden con el tiempo, pero en general con estos pasos anteriores deberías estar bien.

> **IMPORTANTE:** Por favor, pregunta a quien sea que maneje el repositorio ante la duda. Seguro que no le molestará contestarte, y **NUNCA NUNCA uses `--force` o soluciones de IA**. Intenta entenderlo tú y pregunta.

---