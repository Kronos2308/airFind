import os
import re
import argparse
from pathlib import Path

def extract_mac(content: str) -> str:
    """Extrae el valor MAC del contenido usando una expresión regular."""
    match = re.search(r'^MAC:\s*([0-9a-fA-F]{12})\b', content, flags=re.MULTILINE)
    if not match:
        raise ValueError("Formato MAC no encontrado en el contenido")
    return match.group(1).lower()  # Normaliza a minúsculas

def process_keys(output_dir: str):
    """Procesa todas las variables de entorno que terminan en '_KEY'."""
    key_vars = [var for var in os.environ if var.endswith('_KEY')]
    
    if not key_vars:
        print("⚠️ No se encontraron variables que terminen en '_KEY'")
        return

    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    for var_name in key_vars:
        content = os.environ[var_name]
        try:
            mac = extract_mac(content)
            filename = Path(output_dir) / f"{mac}.keys"
            
            with open(filename, 'w') as f:
                f.write(content)
            
            print(f"✅ Archivo generado: {filename} (desde variable: {var_name})")
        except ValueError as e:
            print(f"❌ Error en {var_name}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Genera archivos .keys desde variables _KEY")
    parser.add_argument('--output', '-o', default='keys', help='Directorio de salida')
    args = parser.parse_args()
    
    process_keys(args.output)