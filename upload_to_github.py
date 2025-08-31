import os
import subprocess
import sys

def run_command(command, description):
    """Ejecuta un comando y muestra el resultado"""
    print(f"\n🔄 {description}")
    print(f"Comando: {command}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd=r"c:\Users\LP7\Documents\pyton\templates")
        
        if result.stdout:
            print(f"✅ Output: {result.stdout.strip()}")
        if result.stderr:
            print(f"⚠️ Error: {result.stderr.strip()}")
        
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def main():
    print("🚀 SCRIPT PARA SUBIR DASHBOARD A GITHUB")
    print("=" * 50)
    
    # Cambiar al directorio
    os.chdir(r"c:\Users\LP7\Documents\pyton\templates")
    print(f"📁 Directorio actual: {os.getcwd()}")
    
    # Comandos a ejecutar en orden
    commands = [
        ("git --version", "Verificando Git"),
        ("git status", "Estado actual del repositorio"),
        ("git init", "Inicializando repositorio"),
        ("git remote remove origin", "Removiendo remote anterior (si existe)"),
        ("git remote add origin https://github.com/luispaivav-byte/Master-of-Management-.git", "Agregando repositorio remoto"),
        ("git add .", "Agregando todos los archivos"),
        ("git commit -m \"Dashboard Obras de Arte v1.0 - Aplicacion completa con 5 KPIs, graficos y Excel\"", "Haciendo commit"),
        ("git branch -M main", "Configurando rama main"),
        ("git push -u origin main", "Subiendo a GitHub"),
    ]
    
    for command, description in commands:
        success = run_command(command, description)
        if not success and "remove origin" not in command:
            print(f"❌ Error en: {description}")
            if "push" in command:
                print("\n💡 Posibles soluciones:")
                print("1. Verificar credenciales de GitHub")
                print("2. Usar token de acceso personal")
                print("3. Verificar permisos del repositorio")
        print("-" * 30)
    
    print("\n🎯 PROCESO COMPLETADO")
    print("Revisa https://github.com/luispaivav-byte/Master-of-Management-")

if __name__ == "__main__":
    main()
