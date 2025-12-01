import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from tkinter import *

class PaqueteTuristico:
    def __init__(self, id_paquete, nombre, destino, precio, duracion, categoria):
        self.id_paquete = id_paquete
        self.nombre = nombre
        self.destino = destino
        self.precio = precio
        self.duracion = duracion
        self.categoria = categoria
    
    def to_list(self):
        return [self.id_paquete, self.nombre, self.destino, f"${self.precio:,.2f}", f"{self.duracion} días", self.categoria]

class SistemaGestionPaquetesGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Paquetes Turísticos")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        self.paquetes = []
        self.contador_id = 1
        self.categorias_disponibles = [
            "Playa y Sol", "Aventura", "Cultural", "Romántico", "Familiar",
            "Lujo", "Económico", "Naturaleza", "Ciudad", "Crucero"
        ]
        
        # Datos de ejemplo
        self.agregar_paquete_ejemplo("Playa Paradise", "Cancún", 1200.00, 7, "Playa y Sol")
        self.agregar_paquete_ejemplo("Aventura Andina", "Cusco", 800.00, 5, "Aventura")
        self.agregar_paquete_ejemplo("Europa Clásica", "París, Roma, Madrid", 2500.00, 10, "Cultural")
        
        self.crear_widgets()
        self.actualizar_lista()
    
    def agregar_paquete_ejemplo(self, nombre, destino, precio, duracion, categoria):
        paquete = PaqueteTuristico(self.contador_id, nombre, destino, precio, duracion, categoria)
        self.paquetes.append(paquete)
        self.contador_id += 1
    
    def crear_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text="Sistema de Gestión de Paquetes Turísticos", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Frame de controles
        controles_frame = ttk.LabelFrame(main_frame, text="Acciones", padding="10")
        controles_frame.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.W), padx=(0, 10))
        
        # Botones de acción
        btn_agregar = ttk.Button(controles_frame, text="Agregar Paquete", 
                               command=self.agregar_paquete)
        btn_agregar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        btn_editar = ttk.Button(controles_frame, text="Editar Paquete", 
                              command=self.editar_paquete)
        btn_editar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        
        btn_eliminar = ttk.Button(controles_frame, text="Eliminar Paquete", 
                                command=self.eliminar_paquete)
        btn_eliminar.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)
        
        btn_filtrar = ttk.Button(controles_frame, text="Filtrar por Categoría", 
                               command=self.filtrar_por_categoria)
        btn_filtrar.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5)
        
        btn_mostrar_todos = ttk.Button(controles_frame, text="Mostrar Todos", 
                                     command=self.mostrar_todos)
        btn_mostrar_todos.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=5)
        
        btn_estadisticas = ttk.Button(controles_frame, text="Estadísticas", 
                                    command=self.mostrar_estadisticas)
        btn_estadisticas.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Frame de lista
        lista_frame = ttk.LabelFrame(main_frame, text="Paquetes Turísticos", padding="10")
        lista_frame.grid(row=1, column=1, sticky=(tk.N, tk.S, tk.E, tk.W))
        lista_frame.columnconfigure(0, weight=1)
        lista_frame.rowconfigure(0, weight=1)
        
        # Treeview para mostrar paquetes
        columns = ('ID', 'Nombre', 'Destino', 'Precio', 'Duración', 'Categoría')
        self.tree = ttk.Treeview(lista_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        self.tree.column('ID', width=50)
        self.tree.column('Nombre', width=150)
        self.tree.column('Destino', width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(lista_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.E, tk.W))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Frame de información
        info_frame = ttk.Frame(main_frame)
        info_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.lbl_info = ttk.Label(info_frame, text="Total de paquetes: 0", font=('Arial', 10))
        self.lbl_info.pack(side=tk.LEFT)
    
    def validar_datos(self, precio, duracion):
        """Valida que el precio sea positivo y la duración mayor a 0"""
        if precio <= 0:
            raise ValueError("El precio debe ser un valor positivo mayor a cero")
        if duracion <= 0:
            raise ValueError("La duración debe ser mayor a 0 días")
        return True
    
    def agregar_paquete(self):
        """Abre ventana para agregar nuevo paquete"""
        dialog = AgregarPaqueteDialog(self.root, self.categorias_disponibles, "Agregar Paquete")
        
        if dialog.result:
            nombre, destino, precio, duracion, categoria = dialog.result
            
            try:
                self.validar_datos(precio, duracion)
                paquete = PaqueteTuristico(self.contador_id, nombre, destino, precio, duracion, categoria)
                self.paquetes.append(paquete)
                self.contador_id += 1
                self.actualizar_lista()
                messagebox.showinfo("Éxito", f"Paquete '{nombre}' registrado correctamente con ID: {paquete.id_paquete}")
            except ValueError as e:
                messagebox.showerror("Error", f"Error de validación: {e}")
    
    def editar_paquete(self):
        """Edita el paquete seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor seleccione un paquete para editar")
            return
        
        item = seleccion[0]
        valores = self.tree.item(item)['values']
        id_paquete = valores[0]
        
        paquete = self.buscar_paquete_por_id(id_paquete)
        if not paquete:
            messagebox.showerror("Error", "Paquete no encontrado")
            return
        
        dialog = AgregarPaqueteDialog(
            self.root, 
            self.categorias_disponibles, 
            "Editar Paquete",
            paquete.nombre,
            paquete.destino,
            paquete.precio,
            paquete.duracion,
            paquete.categoria
        )
        
        if dialog.result:
            nombre, destino, precio, duracion, categoria = dialog.result
            
            try:
                self.validar_datos(precio, duracion)
                paquete.nombre = nombre
                paquete.destino = destino
                paquete.precio = precio
                paquete.duracion = duracion
                paquete.categoria = categoria
                
                self.actualizar_lista()
                messagebox.showinfo("Éxito", f"Paquete '{nombre}' actualizado correctamente")
            except ValueError as e:
                messagebox.showerror("Error", f"Error de validación: {e}")
    
    def eliminar_paquete(self):
        """Elimina el paquete seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor seleccione un paquete para eliminar")
            return
        
        item = seleccion[0]
        valores = self.tree.item(item)['values']
        id_paquete = valores[0]
        nombre = valores[1]
        
        confirmacion = messagebox.askyesno(
            "Confirmar Eliminación", 
            f"¿Está seguro de que desea eliminar el paquete '{nombre}'?"
        )
        
        if confirmacion:
            self.paquetes = [p for p in self.paquetes if p.id_paquete != id_paquete]
            self.actualizar_lista()
            messagebox.showinfo("Éxito", f"Paquete '{nombre}' eliminado correctamente")
    
    def filtrar_por_categoria(self):
        """Filtra paquetes por categoría"""
        categoria = simpledialog.askstring(
            "Filtrar por Categoría", 
            "Ingrese la categoría a filtrar:",
            initialvalue=self.categorias_disponibles[0] if self.categorias_disponibles else ""
        )
        
        if categoria:
            paquetes_filtrados = [p for p in self.paquetes if p.categoria.lower() == categoria.lower()]
            self.actualizar_treeview(paquetes_filtrados)
            self.lbl_info.config(text=f"Mostrando {len(paquetes_filtrados)} paquetes en categoría: {categoria}")
    
    def mostrar_todos(self):
        """Muestra todos los paquetes"""
        self.actualizar_lista()
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de los paquetes"""
        if not self.paquetes:
            messagebox.showinfo("Estadísticas", "No hay paquetes registrados")
            return
        
        total_paquetes = len(self.paquetes)
        precio_promedio = sum(p.precio for p in self.paquetes) / total_paquetes
        precio_max = max(p.precio for p in self.paquetes)
        precio_min = min(p.precio for p in self.paquetes)
        
        # Estadísticas por categoría
        categorias_count = {}
        for paquete in self.paquetes:
            if paquete.categoria in categorias_count:
                categorias_count[paquete.categoria] += 1
            else:
                categorias_count[paquete.categoria] = 1
        
        estadisticas_texto = f"""
ESTADÍSTICAS DEL SISTEMA

Total de paquetes: {total_paquetes}
Precio promedio: ${precio_promedio:,.2f}
Precio más alto: ${precio_max:,.2f}
Precio más bajo: ${precio_min:,.2f}

DISTRIBUCIÓN POR CATEGORÍAS:
"""
        for categoria, count in categorias_count.items():
            porcentaje = (count / total_paquetes) * 100
            estadisticas_texto += f"- {categoria}: {count} paquete(s) ({porcentaje:.1f}%)\n"
        
        messagebox.showinfo("Estadísticas del Sistema", estadisticas_texto)
    
    def buscar_paquete_por_id(self, id_paquete):
        """Busca un paquete por su ID"""
        for paquete in self.paquetes:
            if paquete.id_paquete == id_paquete:
                return paquete
        return None
    
    def actualizar_treeview(self, paquetes_lista=None):
        """Actualiza el Treeview con la lista de paquetes"""
        if paquetes_lista is None:
            paquetes_lista = self.paquetes
        
        # Limpiar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar paquetes
        for paquete in paquetes_lista:
            self.tree.insert('', tk.END, values=paquete.to_list())
    
    def actualizar_lista(self):
        """Actualiza la lista completa y la información"""
        self.actualizar_treeview()
        self.lbl_info.config(text=f"Total de paquetes: {len(self.paquetes)}")

class AgregarPaqueteDialog(simpledialog.Dialog):
    def __init__(self, parent, categorias, title, nombre="", destino="", precio="", duracion="", categoria=""):
        self.categorias = categorias
        self.nombre = nombre
        self.destino = destino
        self.precio = precio
        self.duracion = duracion
        self.categoria = categoria
        self.result = None
        super().__init__(parent, title)
    
    def body(self, frame):
        ttk.Label(frame, text="Nombre del paquete:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_nombre = ttk.Entry(frame, width=30)
        self.entry_nombre.grid(row=0, column=1, pady=5, padx=5)
        self.entry_nombre.insert(0, self.nombre)
        
        ttk.Label(frame, text="Destino:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.entry_destino = ttk.Entry(frame, width=30)
        self.entry_destino.grid(row=1, column=1, pady=5, padx=5)
        self.entry_destino.insert(0, self.destino)
        
        ttk.Label(frame, text="Precio ($):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_precio = ttk.Entry(frame, width=30)
        self.entry_precio.grid(row=2, column=1, pady=5, padx=5)
        if self.precio:
            self.entry_precio.insert(0, str(self.precio))
        
        ttk.Label(frame, text="Duración (días):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.entry_duracion = ttk.Entry(frame, width=30)
        self.entry_duracion.grid(row=3, column=1, pady=5, padx=5)
        if self.duracion:
            self.entry_duracion.insert(0, str(self.duracion))
        
        ttk.Label(frame, text="Categoría:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.combo_categoria = ttk.Combobox(frame, values=self.categorias, width=27)
        self.combo_categoria.grid(row=4, column=1, pady=5, padx=5)
        if self.categoria:
            self.combo_categoria.set(self.categoria)
        else:
            self.combo_categoria.set(self.categorias[0] if self.categorias else "")
        
        return self.entry_nombre  # Focus inicial
    
    def validate(self):
        try:
            nombre = self.entry_nombre.get().strip()
            destino = self.entry_destino.get().strip()
            precio_str = self.entry_precio.get().strip()
            duracion_str = self.entry_duracion.get().strip()
            categoria = self.combo_categoria.get().strip()
            
            if not nombre:
                messagebox.showerror("Error", "El nombre del paquete es obligatorio")
                return False
            
            if not destino:
                messagebox.showerror("Error", "El destino es obligatorio")
                return False
            
            if not precio_str:
                messagebox.showerror("Error", "El precio es obligatorio")
                return False
            
            if not duracion_str:
                messagebox.showerror("Error", "La duración es obligatoria")
                return False
            
            if not categoria:
                messagebox.showerror("Error", "La categoría es obligatoria")
                return False
            
            precio = float(precio_str)
            duracion = int(duracion_str)
            
            if precio <= 0:
                messagebox.showerror("Error", "El precio debe ser un valor positivo")
                return False
            
            if duracion <= 0:
                messagebox.showerror("Error", "La duración debe ser mayor a 0 días")
                return False
            
            self.result = (nombre, destino, precio, duracion, categoria)
            return True
            
        except ValueError as e:
            if "could not convert string to float" in str(e):
                messagebox.showerror("Error", "El precio debe ser un número válido")
            elif "invalid literal for int()" in str(e):
                messagebox.showerror("Error", "La duración debe ser un número entero válido")
            else:
                messagebox.showerror("Error", f"Error en los datos: {e}")
            return False

def main():
    root = tk.Tk()
    app = SistemaGestionPaquetesGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()