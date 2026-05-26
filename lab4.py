from Crypto.Cipher import DES, DES3, AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import binascii

def ajustar_clave(clave_str, tamaño_requerido):
    """
    Ajusta dinámicamente la clave al tamaño estricto requerido por el algoritmo.
    """
    clave_bytes = clave_str.encode('utf-8')
    diferencia = tamaño_requerido - len(clave_bytes)
    
    if diferencia > 0:
        # Déficit: Se compensa concatenando bytes estocásticos aleatorios
        clave_bytes += get_random_bytes(diferencia)
    elif diferencia < 0:
        # Exceso: Se trunca drásticamente la cadena
        clave_bytes = clave_bytes[:tamaño_requerido]
        
    return clave_bytes

def ajustar_iv(iv_str, tamaño_requerido):
    iv_bytes = iv_str.encode('utf-8')
    if len(iv_bytes) != tamaño_requerido:
        print(f"[!] Advertencia: El IV debe ser exactamente de {tamaño_requerido} bytes. Truncando/Rellenando con ceros para el laboratorio.")
        iv_bytes = iv_bytes.ljust(tamaño_requerido, b'\0')[:tamaño_requerido]
    return iv_bytes

def ejecutar_cifrado():
    # 2.2 Solicitar datos desde la terminal
    print("--- SISTEMA DE CIFRADO SIMÉTRICO ---")
    algoritmo_eleccion = input("Seleccione algoritmo (DES, 3DES, AES-256): ").strip().upper()
    clave_input = input("Ingrese la Key: ")
    iv_input = input("Ingrese el Vector de Inicialización (IV): ")
    texto_plano = input("Ingrese el Texto a cifrar: ")
    
    # Configuración de parámetros según algoritmo
    if algoritmo_eleccion == "DES":
        modulo = DES
        key_size, iv_size = 8, 8
    elif algoritmo_eleccion == "3DES":
        modulo = DES3
        key_size, iv_size = 24, 8 # Usando Opción 1 (3TDEA)
    elif algoritmo_eleccion == "AES-256":
        modulo = AES
        key_size, iv_size = 32, 16
    else:
        print("Algoritmo no válido.")
        return

    # 2.3 Validación y ajuste de la clave
    clave_final = ajustar_clave(clave_input, key_size)
    iv_final = ajustar_iv(iv_input, iv_size)
    
    print("\n--- RESULTADOS DEL AJUSTE ---")
    print(f"Clave final utilizada (Hex): {binascii.hexlify(clave_final).decode('utf-8')}")
    print(f"IV final utilizado (Hex): {binascii.hexlify(iv_final).decode('utf-8')}")

    # 2.4 Cifrado en modo CBC
    # Se inyecta padding PKCS#7 porque el modo CBC exige múltiplos exactos del bloque
    texto_bytes = texto_plano.encode('utf-8')
    texto_padded = pad(texto_bytes, modulo.block_size)
    
    cipher_encrypt = modulo.new(clave_final, modulo.MODE_CBC, iv_final)
    texto_cifrado = cipher_encrypt.encrypt(texto_padded)
    
    print("\n--- PROCESO DE CIFRADO ---")
    print(f"Texto Cifrado (Base64): {binascii.b2a_base64(texto_cifrado).decode('utf-8').strip()}")
    print(f"Texto Cifrado (Hex): {binascii.hexlify(texto_cifrado).decode('utf-8')}")

    # 2.4 Descifrado en modo CBC
    cipher_decrypt = modulo.new(clave_final, modulo.MODE_CBC, iv_final)
    texto_descifrado_padded = cipher_decrypt.decrypt(texto_cifrado)
    texto_descifrado = unpad(texto_descifrado_padded, modulo.block_size)
    
    print("\n--- PROCESO DE DESCIFRADO ---")
    print(f"Texto Descifrado: {texto_descifrado.decode('utf-8')}")

if __name__ == "__main__":
    ejecutar_cifrado()