import matplotlib.pyplot as plt
import networkx as nx

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijos = []
        self.padre = None

    def agregar_hijo(self, nodo_hijo):
        nodo_hijo.padre = self
        self.hijos.append(nodo_hijo)

    def eliminar_hijo(self, nombre):
        for hijo in self.hijos:
            if hijo.nombre == nombre:
                self.hijos.remove(hijo)
                return True
        return False

def buscar_nodo(nodo, nombre):
    if nodo.nombre == nombre:
        return nodo
    for hijo in nodo.hijos:
        encontrado = buscar_nodo(hijo, nombre)
        if encontrado:
            return encontrado
    return None

def mostrar_contenido(carpeta_actual):
    if not carpeta_actual.hijos:
        print(f"La carpeta '{carpeta_actual.nombre}' está vacía.\n")
    else:
        print(f"Carpetas dentro de '{carpeta_actual.nombre}':")
        for hijo in carpeta_actual.hijos:
            print(f" - {hijo.nombre}")
        print()

def dibujar_arbol(raiz):
    G = nx.DiGraph()

    def agregar_aristas(nodo):
        for hijo in nodo.hijos:
            G.add_edge(nodo.nombre, hijo.nombre)
            agregar_aristas(hijo)

    agregar_aristas(raiz)

    pos = nx.spring_layout(G)  
    nx.draw(G, pos, with_labels=True, arrows=False, node_size=2000,
            node_color="lightblue", font_weight="bold", font_size=10)
    plt.show()

def sistema_de_archivos():
    nombre_raiz = input("Ingrese el nombre de la carpeta raíz: ")
    raiz = Nodo(nombre_raiz)
    carpeta_actual = raiz

    while True:
        print("\n===== MENÚ DE OPCIONES =====")
        print(f"Carpeta actual: {carpeta_actual.nombre}")
        print("1. Crear nueva carpeta")
        print("2. Mostrar carpetas existentes")
        print("3. Eliminar una carpeta")
        print("4. Ir hasta una carpeta")
        print("5. Subir una carpeta")
        print("6. Ver estructura gráfica")
        print("7. Salir")
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre de la nueva carpeta: ")
            nueva = Nodo(nombre)
            carpeta_actual.agregar_hijo(nueva)
            print(f"Carpeta '{nombre}' creada dentro de '{carpeta_actual.nombre}'.\n")

        elif opcion == "2":
            mostrar_contenido(carpeta_actual)

        elif opcion == "3":
            nombre = input("Ingrese el nombre de la carpeta a eliminar: ")
            if carpeta_actual.eliminar_hijo(nombre):
                print(f"Carpeta '{nombre}' eliminada correctamente.\n")
            else:
                print(f"No se encontró la carpeta '{nombre}'.\n")

        elif opcion == "4":
            nombre = input("Ingrese el nombre de la carpeta a la que desea entrar: ")
            destino = None
            for hijo in carpeta_actual.hijos:
                if hijo.nombre == nombre:
                    destino = hijo
                    break
            if destino:
                carpeta_actual = destino
                print(f"Ahora estás en la carpeta '{carpeta_actual.nombre}'.\n")
            else:
                print(f"No existe la carpeta '{nombre}' dentro de '{carpeta_actual.nombre}'.\n")

        elif opcion == "5":
            if carpeta_actual.padre:
                carpeta_actual = carpeta_actual.padre
                print(f"Has regresado a '{carpeta_actual.nombre}'.\n")
            else:
                print("Ya estás en la carpeta raíz.\n")

        elif opcion == "6":
            print("Mostrando estructura del sistema de carpetas...")
            dibujar_arbol(raiz)

        elif opcion == "7":
            print("Saliendo del sistema de archivos. ¡Hasta luego!")
            break

        else:
            print("Opción inválida, intente de nuevo.\n")

if __name__ == "__main__":
    sistema_de_archivos()
