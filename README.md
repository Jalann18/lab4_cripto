# Laboratorio 4: Criptografía - Cifrado Simétrico

Este repositorio contiene la implementación y validación práctica de algoritmos de cifrado simétrico utilizando la biblioteca **PyCryptodome** en Python. Se implementan y comparan los algoritmos **DES**, **3DES** (Triple DES) y **AES-256**, contrastando sus resultados con la herramienta **CyberChef** para asegurar su correcto funcionamiento y alineación criptográfica.

---

## 🚀 Características del Proyecto

- **Soporte Multialgoritmo**: Selección interactiva entre DES, 3DES y AES-256.
- **Ajuste Dinámico de Claves**: Relleno (padding) con bytes estocásticos aleatorios si la clave ingresada es menor a la requerida, o truncado si excede el tamaño.
- **Manejo Estricto de IV**: Asegura que el Vector de Inicialización (IV) cumpla exactamente con el tamaño de bloque requerido en modo CBC.
- **Cifrado CBC con PKCS#7**: Cifrado y descifrado seguro garantizando bloques completos.
- **Salidas Duales**: Visualización de los resultados en codificación **Base64** y **Hexadecimal**.

---

## 🛠️ Requisitos e Instalación

Para ejecutar el script locally, asegúrate de tener instalado Python 3 y la biblioteca `pycryptodome`.

1. **Instalar dependencias**:
   ```bash
   pip install pycryptodome
   ```

2. **Ejecutar el laboratorio**:
   ```bash
   python lab4.py
   ```

---

## 📊 Demostración y Validación

A continuación se presentan las capturas de pantalla que validan la equivalencia exacta del texto cifrado entre CyberChef y la consola de ejecución de Python utilizando los siguientes parámetros:
- **Algoritmo**: `AES-256` en modo `CBC`
- **Key**: `mi_clave_secreta_udp_2026` (ajustada a Hex)
- **IV**: `vector_inicial_16` (ajustada a Hex)
- **Texto a cifrar**: `Hola mundo desde el lab de criptografia`

### 🛡️ 1. Validación en CyberChef
Se configuró la receta de AES Encrypt con la clave e IV correspondientes, obteniendo el texto cifrado coincidente.

![Validación en CyberChef](cyberchef.png)

### 💻 2. Ejecución en Consola (Python)
Ejecución interactiva del script `lab4.py` que muestra los mismos valores intermedios (Key/IV ajustados) y el resultado hexadecimal idéntico.

![Ejecución en Consola](terminal.png)

---

## 📖 Detalles Técnicos del Script

El archivo principal [`lab4.py`](lab4.py) contiene las funciones clave de ajuste y el flujo interactivo:

- `ajustar_clave(clave_str, tamaño_requerido)`:
  Adapta la contraseña ingresada por el usuario al tamaño exacto en bytes necesario para el cifrado (e.g., 32 bytes para AES-256).
- `ajustar_iv(iv_str, tamaño_requerido)`:
  Verifica y ajusta el tamaño del IV para evitar excepciones del cifrador.
- **Esquema de Relleno**:
  Se utiliza `Crypto.Util.Padding.pad` con el tamaño de bloque del algoritmo seleccionado (`modulo.block_size`) antes de realizar la operación en modo `CBC`.
