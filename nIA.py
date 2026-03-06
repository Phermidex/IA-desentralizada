import sqlite3
import hashlib

class KernelRazonamiento:
    """Motor de lógica pura: No guarda datos, solo procesa reglas."""
    
    def procesar_consulta(self, schema_data, query):
        print(f"\n[KERNEL] Analizando consulta: '{query}'")
        # Simulación de razonamiento lógico sobre datos aislados
        contexto = " ".join([str(v) for v in schema_data])
        return f"Resultado basado en tu Schema: 'Detección de patrón en {contexto}'"

class SistemaEinstein:
    def __init__(self):
        # Base de datos centralizada pero con Schemas aislados
        self.db = sqlite3.connect(":memory:") 
        self.cursor = self.db.cursor()
        self._inicializar_infraestructura()

    def _inicializar_infraestructura(self):
        # El Kernel solo conoce la estructura, no el contenido personal
        self.cursor.execute("CREATE TABLE global_schemas (user_id TEXT, modulo TEXT, contenido TEXT)")

    def registrar_usuario(self, id_unico, datos_salud, datos_pro):
        """Crea la 'Biblioteca Virtualizada' privada."""
        id_hash = hashlib.sha256(id_unico.encode()).hexdigest()
        self.cursor.executemany("INSERT INTO global_schemas VALUES (?, ?, ?)", [
            (id_hash, 'Salud', datos_salud),
            (id_hash, 'Profesional', datos_pro)
        ])
        return id_hash

    def acceso_soberano(self, id_unico, query, modulo):
        """Solo se materializan datos si la llave (ID) es correcta."""
        id_hash = hashlib.sha256(id_unico.encode()).hexdigest()
        
        # Paginación Semántica: Solo recuperamos el módulo solicitado
        self.cursor.execute(
            "SELECT contenido FROM global_schemas WHERE user_id = ? AND modulo = ?", 
            (id_hash, modulo)
        )
        data = self.cursor.fetchone()

        if data:
            kernel = KernelRazonamiento()
            return kernel.procesar_consulta(data, query)
        else:
            return "ERROR: Acceso denegado o ID inexistente."

# --- EJECUCIÓN DEL PROTOCOLO ---

einstein = SistemaEinstein()

# 1. Registro de un usuario con su ID Único (Semilla)
mi_id = "USER-ALPHA-99"
einstein.registrar_usuario(mi_id, "Ritmo cardíaco 75bpm", "Proyecto Einstein fase 1")

# 2. Intento de acceso legítimo al Schema 'Profesional'
print("--- ACCESO AUTORIZADO ---")
respuesta = einstein.acceso_soberano(mi_id, "Estado de mi trabajo", "Profesional")
print(respuesta)

# 3. Simulación de la soberanía: Si el ID es incorrecto, los datos son ruido
print("\n--- INTENTO DE ACCESO EXTERNO (SIN ID) ---")
print(einstein.acceso_soberano("HACKER_ID", "Dame sus datos", "Salud"))
