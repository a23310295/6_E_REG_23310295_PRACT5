import tkinter as tk
from tkinter import messagebox

# Definición del Grafo (Lista de aristas: nodo1, nodo2, peso)
# Representa los enlaces de comunicación posibles entre drones o estaciones (A-F)
aristas_grafo = [
    ('A', 'B', 4), ('A', 'C', 2),
    ('B', 'C', 1), ('B', 'D', 5),
    ('C', 'D', 8), ('C', 'E', 10),
    ('D', 'E', 2), ('D', 'F', 6),
    ('E', 'F', 3)
]

nodos_disponibles = ['A', 'B', 'C', 'D', 'E', 'F']

# Estructura Union-Find para detectar ciclos eficientemente
class DisjointSet:
    def __init__(self, vertices):
        self.padre = {v: v for v in vertices}
        self.rango = {v: 0 for v in vertices}

    def buscar(self, vertice):
        if self.padre[vertice] != vertice:
            self.padre[vertice] = self.buscar(self.padre[vertice])
        return self.padre[vertice]

    def union(self, v1, v2):
        raiz1 = self.buscar(v1)
        raiz2 = self.buscar(v2)
        if raiz1 != raiz2:
            if self.rango[raiz1] > self.rango[raiz2]:
                self.padre[raiz2] = raiz1
            else:
                self.padre[raiz1] = raiz2
                if self.rango[raiz1] == self.rango[raiz2]:
                    self.rango[raiz2] += 1
            return True
        return False

def algoritmo_kruskal(modo="minimo"):
    print(f"\n--- INICIANDO ALGORITMO DE KRUSKAL ({modo.upper()}) ---")
    
    # 1. Ordenar las aristas según el modo
    if modo == "minimo":
        aristas_ordenadas = sorted(aristas_grafo, key=lambda item: item[2])
        print("Aristas ordenadas de MENOR a MAYOR costo:")
    else:
        aristas_ordenadas = sorted(aristas_grafo, key=lambda item: item[2], reverse=True)
        print("Aristas ordenadas de MAYOR a MENOR costo:")
        
    for a in aristas_ordenadas:
        print(f"  {a[0]} - {a[1]} (Costo: {a[2]})")

    ds = DisjointSet(nodos_disponibles)
    arbol_expansion = []
    costo_total = 0
    paso = 1

    # 2. Procesar las aristas
    for origen, destino, peso in aristas_ordenadas:
        print(f"\nPaso {paso}: Evaluando arista {origen} - {destino} (Costo: {peso})")
        paso += 1
        
        # Verificar si unir estos nodos crea un ciclo
        if ds.buscar(origen) != ds.buscar(destino):
            ds.union(origen, destino)
            arbol_expansion.append((origen, destino, peso))
            costo_total += peso
            print(f"  ¡Aceptada! No genera ciclo. Añadida al árbol.")
        else:
            print(f"  [Rechazada] Genera un ciclo cerrado (bucle). Se descarta.")

    print(f"\n--- ALGORITMO FINALIZADO ---")
    print(f"Costo total del árbol generado: {costo_total}")
    return arbol_expansion, costo_total

# --- Interfaz Gráfica (Puntos Extra) ---
def simular_minimo():
    arbol, costo = algoritmo_kruskal("minimo")
    mostrar_resultado("MÍNIMO", arbol, costo)

def simular_maximo():
    arbol, costo = algoritmo_kruskal("maximo")
    mostrar_resultado("MÁXIMO", arbol, costo)

def mostrar_resultado(tipo, arbol, costo):
    conexiones_texto = ", ".join([f"{o}-{d}({p})" for o, d, p in arbol])
    resultado_texto.set(f"Árbol {tipo} detectado:\n{conexiones_texto}\n\nCoste Final: {costo}")
    messagebox.showinfo("Simulación Exitosa", f"Cálculo del Árbol {tipo} completado. Revisa la consola para el paso a paso.")

# Configuración de la Ventana Tkinter
ventana = tk.Tk()
ventana.title("Simulador de Kruskal - IA")
ventana.geometry("450x360")

tk.Label(ventana, text="Simulador Kruskal (Máximo y Mínimo Coste)", font=("Arial", 12, "bold")).pack(pady=15)
tk.Label(ventana, text="Grafo de Red: Nodos A, B, C, D, E, F", font=("Arial", 10, "italic"), fg="gray").pack()

# Contenedor para botones
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=20)

btn_min = tk.Button(frame_botones, text="Calcular Coste MÍNIMO", command=simular_minimo, bg="#2ecc71", fg="white", font=("Arial", 10, "bold"), width=20, height=2)
btn_min.grid(row=0, column=0, padx=10)

btn_max = tk.Button(frame_botones, text="Calcular Coste MÁXIMO", command=simular_maximo, bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), width=20, height=2)
btn_max.grid(row=0, column=1, padx=10)

# Zona de Resultados
resultado_texto = tk.StringVar()
resultado_texto.set("Selecciona una opción para ver las conexiones finales...")
lbl_resultado = tk.Label(ventana, textvariable=resultado_texto, font=("Arial", 10, "bold"), fg="#2c3e50", justify="center")
lbl_resultado.pack(pady=20)

ventana.mainloop()