import datetime
import pandas as pd
import os

# -------------------------------
# Nodo de la lista (tarea)
# -------------------------------
class Nodo:
    contador_id = 1  # ID autoincremental

    def __init__(self, nombre_tarea, fecha_limite, tag, prioridad,
                 descripcion, estado, duracion_estimada, persona_asignada):
        self.id = Nodo.contador_id
        Nodo.contador_id += 1

        self.nombre_tarea = nombre_tarea
        self.descripcion = descripcion
        self.fecha_limite = fecha_limite
        self.fecha_creacion = str(datetime.date.today())
        self.tag = tag
        self.prioridad = prioridad
        self.estado = estado
        self.duracion_estimada = duracion_estimada
        self.persona_asignada = persona_asignada

        self.siguiente = None


# -------------------------------
# Lista simplemente enlazada
# -------------------------------
class ListaSimple:
    def __init__(self):
        self.cabeza = None

    def agregar_tarea(self, nombre, fecha, tag, prioridad,
                      descripcion, estado, duracion_estimada, persona_asignada):
        nueva_tarea = Nodo(nombre, fecha, tag, prioridad,
                           descripcion, estado, duracion_estimada, persona_asignada)
        nueva_tarea.siguiente = self.cabeza
        self.cabeza = nueva_tarea
        print(f"✅ Tarea agregada: {nombre} (ID: {nueva_tarea.id})\n")

    def visualizar_agenda(self):
        actual = self.cabeza
        if not actual:
            print("⚠️ La agenda está vacía.\n")
            return
        print("\n📋 Lista de tareas pendientes:")
        while actual:
            self.mostrar_tarea(actual)
            actual = actual.siguiente

    def mostrar_tarea(self, tarea):
        print(f"🔹 ID: {tarea.id}")
        print(f"   📝 Tarea: {tarea.nombre_tarea}")
        print(f"   🗒️ Descripción: {tarea.descripcion}")
        print(f"   📅 Fecha límite: {tarea.fecha_limite}")
        print(f"   🗓️ Fecha de creación: {tarea.fecha_creacion}")
        print(f"   🏷️ Tag: {tarea.tag}")
        print(f"   ⚠️ Prioridad: {tarea.prioridad}")
        print(f"   📌 Estado: {tarea.estado}")
        print(f"   ⏱️ Duración estimada: {tarea.duracion_estimada}")
        print(f"   👤 Persona asignada: {tarea.persona_asignada}\n")

    def buscar_tarea(self, criterio, valor):
        actual = self.cabeza
        encontrados = []

        while actual:
            if criterio == "id" and str(actual.id) == str(valor):
                encontrados.append(actual)
            elif criterio == "nombre" and valor.lower() in actual.nombre_tarea.lower():
                encontrados.append(actual)
            elif criterio == "descripcion" and valor.lower() in actual.descripcion.lower():
                encontrados.append(actual)
            elif criterio == "fecha" and valor == actual.fecha_limite:
                encontrados.append(actual)
            elif criterio == "tag" and valor.lower() == actual.tag.lower():
                encontrados.append(actual)
            elif criterio == "prioridad" and valor.lower() == actual.prioridad.lower():
                encontrados.append(actual)
            elif criterio == "estado" and valor.lower() == actual.estado.lower():
                encontrados.append(actual)
            elif criterio == "duracion" and valor.lower() in actual.duracion_estimada.lower():
                encontrados.append(actual)
            elif criterio == "persona" and valor.lower() in actual.persona_asignada.lower():
                encontrados.append(actual)
            elif criterio == "creacion" and valor == actual.fecha_creacion:
                encontrados.append(actual)

            actual = actual.siguiente

        if encontrados:
            print(f"\n🔍 Tareas encontradas por {criterio}:")
            for tarea in encontrados:
                self.mostrar_tarea(tarea)
        else:
            print("⚠️ No se encontraron tareas con ese criterio.\n")

    def exportar_a_excel(self):
        if not self.cabeza:
            print("⚠️ No hay tareas para exportar.\n")
            return False
            
        datos = []
        actual = self.cabeza
        
        while actual:
            datos.append({
                "ID": actual.id,
                "Tarea": actual.nombre_tarea,
                "Descripción": actual.descripcion,
                "Fecha Límite": actual.fecha_limite,
                "Fecha Creación": actual.fecha_creacion,
                "Tag": actual.tag,
                "Prioridad": actual.prioridad,
                "Estado": actual.estado,
                "Duración Estimada": actual.duracion_estimada,
                "Persona Asignada": actual.persona_asignada
            })
            actual = actual.siguiente
        
        # Crear DataFrame
        df = pd.DataFrame(datos)
        
        # Obtener la ruta del escritorio
        escritorio = os.path.join(os.path.expanduser("~"), "Desktop")
        nombre_archivo = f"agenda_tareas_{datetime.date.today()}.xlsx"
        ruta_completa = os.path.join(escritorio, nombre_archivo)
        
        try:
            # Exportar a Excel
            df.to_excel(ruta_completa, index=False)
            print(f"💾 Guardado exitosamente en el escritorio: {nombre_archivo}\n")
            return True
        except Exception as e:
            print(f"❌ Error al exportar a Excel: {e}\n")
            return False


# -------------------------------
# Menús de selección
# -------------------------------
def menu_tags():
    tags = ["Trabajo", "Universidad", "Colegio", "Ocio"]
    print("\nSeleccione un tag:")
    for i, tag in enumerate(tags, 1):
        print(f"{i}. {tag}")
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= len(tags):
                return tags[opcion - 1]
            else:
                print("⚠️ Opción inválida. Intente de nuevo.")
        except ValueError:
            print("⚠️ Ingrese un número válido.")

def menu_prioridades():
    prioridades = ["Alta", "Media", "Baja", "Urgente"]
    print("\nSeleccione la prioridad:")
    for i, prioridad in enumerate(prioridades, 1):
        print(f"{i}. {prioridad}")
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= len(prioridades):
                return prioridades[opcion - 1]
            else:
                print("⚠️ Opción inválida. Intente de nuevo.")
        except ValueError:
            print("⚠️ Ingrese un número válido.")

def obtener_fecha():
    print(f"📅 Fecha actual: {datetime.date.today()}")
    while True:
        fecha = input("Ingrese fecha límite (YYYY-MM-DD): ")
        try:
            datetime.datetime.strptime(fecha, "%Y-%m-%d")
            return fecha
        except ValueError:
            print("⚠️ Formato de fecha inválido. Intente nuevamente.")

def menu_busqueda(lista):
    print("\nBuscar tarea por:")
    print("1. ID")
    print("2. Nombre")
    print("3. Descripción")
    print("4. Fecha límite")
    print("5. Tag")
    print("6. Prioridad")
    print("7. Estado")
    print("8. Duración estimada")
    print("9. Persona asignada")
    print("10. Fecha de creación")
    opcion = input("Ingrese opción: ")

    if opcion == "1":
        valor = input("🔍 Ingrese ID: ")
        lista.buscar_tarea("id", valor)
    elif opcion == "2":
        valor = input("🔍 Ingrese nombre o parte del nombre: ")
        lista.buscar_tarea("nombre", valor)
    elif opcion == "3":
        valor = input("🔍 Ingrese descripción o parte de ella: ")
        lista.buscar_tarea("descripcion", valor)
    elif opcion == "4":
        valor = input("🔍 Ingrese fecha límite (YYYY-MM-DD): ")
        lista.buscar_tarea("fecha", valor)
    elif opcion == "5":
        valor = menu_tags()
        lista.buscar_tarea("tag", valor)
    elif opcion == "6":
        valor = menu_prioridades()
        lista.buscar_tarea("prioridad", valor)
    elif opcion == "7":
        valor = input("🔍 Ingrese estado (Pendiente, En progreso, Completada): ")
        lista.buscar_tarea("estado", valor)
    elif opcion == "8":
        valor = input("🔍 Ingrese duración estimada (ej. 2h o 90min): ")
        lista.buscar_tarea("duracion", valor)
    elif opcion == "9":
        valor = input("🔍 Ingrese nombre de la persona asignada: ")
        lista.buscar_tarea("persona", valor)
    elif opcion == "10":
        valor = input("🔍 Ingrese fecha de creación (YYYY-MM-DD): ")
        lista.buscar_tarea("creacion", valor)
    else:
        print("⚠️ Opción inválida.")


# -------------------------------
# Cargar tareas simuladas
# -------------------------------
def cargar_tareas_simuladas(lista):
    tareas_simuladas = [
        ("Enviar informe", "2025-09-20", "Trabajo", "Alta", "Informe semanal", "Pendiente", "2h", "Ana"),
        ("Estudiar para examen", "2025-09-21", "Universidad", "Urgente", "Capítulos 3-5", "En progreso", "3h", "Luis"),
        ("Lavar el auto", "2025-09-22", "Ocio", "Baja", "Lavado completo", "Pendiente", "1h", "Carlos"),
        ("Revisión de proyecto", "2025-09-25", "Trabajo", "Media", "Revisar entregables", "Pendiente", "1.5h", "Ana"),
        ("Leer capítulo 5", "2025-09-23", "Universidad", "Media", "Teoría moderna", "Completada", "45min", "Luis"),
        ("Practicar deporte", "2025-09-24", "Ocio", "Baja", "Entrenamiento físico", "Pendiente", "1h", "Pedro"),
        ("Entregar tarea de mate", "2025-09-26", "Colegio", "Alta", "Álgebra lineal", "En progreso", "1h", "María"),
        ("Ver película", "2025-09-27", "Ocio", "Media", "Película recomendada", "Completada", "2h", "Sara"),
        ("Reunión con jefe", "2025-09-19", "Trabajo", "Urgente", "Reunión mensual", "Pendiente", "30min", "Ana"),
        ("Comprar útiles escolares", "2025-09-28", "Colegio", "Alta", "Lista del colegio", "Pendiente", "1.5h", "Pedro")
    ]

    print("\n📦 Cargando tareas simuladas...\n")
    for tarea in tareas_simuladas:
        lista.agregar_tarea(*tarea)


# -------------------------------
# Menú principal
# -------------------------------
def menu():
    lista_tareas = ListaSimple()
    cargar_tareas_simuladas(lista_tareas)

    while True:
        print("\n==== GESTOR DE TAREAS ====")
        print("1. Agregar tarea")
        print("2. Buscar tarea")
        print("3. Visualizar agenda")
        print("4. Exportar a Excel")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("📝 Nombre de la tarea: ")
            descripcion = input("📄 Descripción: ")
            fecha = obtener_fecha()
            tag = menu_tags()
            prioridad = menu_prioridades()
            estado = input("📌 Estado (Pendiente / En progreso / Completada): ")
            duracion = input("⏱️ Duración estimada: ")
            persona = input("👤 Persona asignada: ")

            lista_tareas.agregar_tarea(nombre, fecha, tag, prioridad,
                                       descripcion, estado, duracion, persona)
        elif opcion == "2":
            menu_busqueda(lista_tareas)
        elif opcion == "3":
            lista_tareas.visualizar_agenda()
        elif opcion == "4":
            lista_tareas.exportar_a_excel()
        elif opcion == "5":
            print("👋 Saliendo del gestor. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida. Intente de nuevo.")


# -------------------------------
# Punto de entrada
# -------------------------------
if __name__ == "__main__":
    menu()