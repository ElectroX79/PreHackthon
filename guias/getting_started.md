# Getting started (WIP)

Casi siempre sera similar a los pasos siguientes, pero interesa entenderlos.

## 1. Clonar el repositorio

Primero, vamos a descargar el repositorio y prepararlo para trabajar en local.

```bash
# Crear una carpeta (pon el nombre que quieras)
mkdir ~/PreHackthon_bitxlamarato

# Nos movemos a la carpeta
cd ~/PreHackthon_bitxlamarato

# Clonamos el repositorio para tenerlo en local y trabajar
git clone https://github.com/ElectroX79/PreHackthon

# Nos movemos a la carpeta del repositorio
cd ~/PreHackthon_bitxlamarato/PreHackthon

# Esto lo hablaremos en la sección de Git, pero es importante
git checkout develop

# Usar siempre antes de trabajar
git pull
```

> Si no tienes Python instalado: [Guía rápida](https://python-guide-es.readthedocs.io/es/latest/starting/install3/linux.html).

## 2. Crear un entorno virtual de Python

**NUNCA** deberías instalar dependencias de Python directamente sobre `home`, es decir, ejecutar `pip install` sin tener un entorno virtual activado (en Debian, por ejemplo, lo prohíben sin `sudo`).

En su lugar, crea un entorno con `venv`, que es activable y desactivable cuando quieras. Allí instalas librerías y dependencias sin contaminar el ordenador completo.

A continuación tienes cómo hacerlo:

```bash
# Opcional: si no tienes una carpeta creada, créala en home
mkdir -p ~/my_venvs

# Crear el entorno para guardar dependencias y librerías
python3 -m venv ~/my_venvs/hackthon_venv

# Activar el entorno
source ~/my_venvs/hackthon_venv/bin/activate
```

## 3. Instalar dependencias básicas

Una vez activado el entorno virtual, instala las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

**(OPCIONAL)** Para imprimir y guardar en un archivo los detalles y versiones de las librerías instaladas:

```bash
pip freeze > requirements.txt
```