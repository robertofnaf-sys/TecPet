import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
from mysql.connector import Error


# ==========================================
# MÓDULO DE TRABAJADORES (Separado como en PDF)
# ==========================================
class InsertarTrabajador(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Insertar Trabajador")
        self.geometry("600x450")
        self.bg_color = "#F2F8FC"  # Azul muy claro
        self.configure(bg=self.bg_color)
        self.grab_set()

        main_frame = tk.Frame(self, bg=self.bg_color)
        main_frame.pack(expand=True)

        fuente_lbl = ("Arial", 10, "bold")
        fuente_entry = ("Arial", 10)

        # --- Formulario ---
        tk.Label(main_frame, text="Nombre:", bg=self.bg_color, font=fuente_lbl).grid(row=0, column=0, pady=8,
                                                                                     sticky="e")
        self.entry_nombre = tk.Entry(main_frame, width=40, font=fuente_entry)
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=8, sticky="w")

        tk.Label(main_frame, text="Teléfono:", bg=self.bg_color, font=fuente_lbl).grid(row=1, column=0, pady=8,
                                                                                       sticky="e")
        self.entry_tel = tk.Entry(main_frame, width=40, font=fuente_entry)
        self.entry_tel.grid(row=1, column=1, padx=10, pady=8, sticky="w")

        tk.Label(main_frame, text="Correo:", bg=self.bg_color, font=fuente_lbl).grid(row=2, column=0, pady=8,
                                                                                     sticky="e")
        self.entry_correo = tk.Entry(main_frame, width=40, font=fuente_entry)
        self.entry_correo.grid(row=2, column=1, padx=10, pady=8, sticky="w")

        tk.Label(main_frame, text="Contraseña:", bg=self.bg_color, font=fuente_lbl).grid(row=3, column=0, pady=8,
                                                                                         sticky="e")
        self.entry_pass = tk.Entry(main_frame, width=40, font=fuente_entry)
        self.entry_pass.grid(row=3, column=1, padx=10, pady=8, sticky="w")

        tk.Label(main_frame, text="Salario:", bg=self.bg_color, font=fuente_lbl).grid(row=4, column=0, pady=8,
                                                                                      sticky="e")
        self.entry_salario = tk.Entry(main_frame, width=40, font=fuente_entry)
        self.entry_salario.grid(row=4, column=1, padx=10, pady=8, sticky="w")

        # --- Radio Buttons (Turno) ---
        tk.Label(main_frame, text="Turno:", bg=self.bg_color, font=fuente_lbl).grid(row=5, column=0, pady=8, sticky="e")
        frame_turno = tk.Frame(main_frame, bg=self.bg_color)
        frame_turno.grid(row=5, column=1, sticky="w", padx=5)
        self.var_turno = tk.StringVar(value="matutino")
        tk.Radiobutton(frame_turno, text="Matutino", variable=self.var_turno, value="matutino", bg=self.bg_color).pack(
            side="left")
        tk.Radiobutton(frame_turno, text="Vespertino", variable=self.var_turno, value="vespertino",
                       bg=self.bg_color).pack(side="left")

        # --- Radio Buttons (Rol) ---
        tk.Label(main_frame, text="Rol:", bg=self.bg_color, font=fuente_lbl).grid(row=6, column=0, pady=8, sticky="e")
        frame_rol = tk.Frame(main_frame, bg=self.bg_color)
        frame_rol.grid(row=6, column=1, sticky="w", padx=5)
        self.var_rol = tk.IntVar(value=3)  # 1=Dueño, 2=Admin, 3=Trabajador
        tk.Radiobutton(frame_rol, text="Dueño", variable=self.var_rol, value=1, bg=self.bg_color).pack(side="left")
        tk.Radiobutton(frame_rol, text="Administrador", variable=self.var_rol, value=2, bg=self.bg_color).pack(
            side="left")
        tk.Radiobutton(frame_rol, text="Trabajador", variable=self.var_rol, value=3, bg=self.bg_color).pack(side="left")

        # --- Botones ---
        frame_btns = tk.Frame(main_frame, bg=self.bg_color)
        frame_btns.grid(row=7, column=0, columnspan=2, pady=20)
        tk.Button(frame_btns, text="Guardar", bg="#0078D7", fg="white", font=("Arial", 10, "bold"), width=15,
                  relief="flat", command=self.guardar).pack(pady=5)
        tk.Button(frame_btns, text="Cerrar", bg="#D9534F", fg="white", font=("Arial", 10, "bold"), width=15,
                  relief="flat", command=self.destroy).pack(pady=5)

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def guardar(self):
        nombre = self.entry_nombre.get().strip()
        tel = self.entry_tel.get().strip()
        correo = self.entry_correo.get().strip()
        password = self.entry_pass.get().strip()
        salario = self.entry_salario.get().strip()
        turno = self.var_turno.get()
        rol = self.var_rol.get()

        if not nombre or not password:
            messagebox.showwarning("Aviso", "Nombre y Contraseña son obligatorios.")
            return

        if not salario: salario = 0

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = "INSERT INTO users (username, password_hash, role_id, telefono, correo, salario, turno) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (nombre, password, rol, tel, correo, float(salario), turno))
            conexion.commit()
            messagebox.showinfo("Éxito", "Trabajador registrado correctamente.")
            self.destroy()
        except Error as e:
            messagebox.showerror("Error", f"No se pudo guardar:\n{e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ConsultarTrabajadores(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Lista de Trabajadores")
        self.geometry("900x400")
        self.bg_color = "#F2F8FC"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("ID", "Nombre", "Teléfono", "Correo", "Salario", "Turno", "Rol")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 30, "Nombre": 200, "Teléfono": 100, "Correo": 180, "Salario": 80, "Turno": 80, "Rol": 100}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        tk.Button(self, text="Cerrar", bg="#D9534F", fg="white", font=("Arial", 11, "bold"), relief="flat", width=15,
                  command=self.destroy).pack(pady=15)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT u.user_id, u.username, u.telefono, u.correo, u.salario, u.turno, r.role_name
                    FROM users u
                             JOIN roles r ON u.role_id = r.role_id
                    WHERE u.is_active = 1 \
                    """
            cursor.execute(query)
            for fila in cursor.fetchall():
                tel = fila[2] if fila[2] else "----"
                correo = fila[3] if fila[3] else "----"
                salario = f"${fila[4]:,.0f}" if fila[4] else "----"
                turno = fila[5] if fila[5] else "----"
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], tel, correo, salario, turno, fila[6]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class EliminarTrabajador(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Eliminar trabajadores")
        self.geometry("900x400")
        self.bg_color = "#F2F8FC"
        self.configure(bg=self.bg_color)
        self.grab_set()

        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("ID", "Nombre", "Teléfono", "Correo", "Contraseña", "Salario", "Turno", "Rol")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 30, "Nombre": 180, "Teléfono": 100, "Correo": 160, "Contraseña": 80, "Salario": 80, "Turno": 80,
                  "Rol": 100}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        frame_btns = tk.Frame(self, bg=self.bg_color)
        frame_btns.pack(pady=10)
        tk.Button(frame_btns, text="Eliminar trabajador Seleccionado", bg="#D9534F", fg="white",
                  font=("Arial", 10, "bold"), relief="flat", command=self.eliminar).pack(side="left", padx=10)
        tk.Button(frame_btns, text="Cerrar", bg="#337AB7", fg="white", font=("Arial", 10, "bold"), relief="flat",
                  width=15, command=self.destroy).pack(side="left", padx=10)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            # En la vista de eliminar piden mostrar la contraseña (segun la captura)
            query = """
                    SELECT u.user_id, \
                           u.username, \
                           u.telefono, \
                           u.correo, \
                           '123' as pass_visual, \
                           u.salario, \
                           u.turno, \
                           r.role_name
                    FROM users u \
                             JOIN roles r ON u.role_id = r.role_id \
                    WHERE u.is_active = 1 \
                    """
            cursor.execute(query)
            for f in cursor.fetchall():
                tel = f[2] if f[2] else "----"
                correo = f[3] if f[3] else "----"
                salario = f"${f[5]:,.0f}" if f[5] else "----"
                turno = f[6] if f[6] else "----"
                self.tabla.insert("", tk.END, values=(f[0], f[1], tel, correo, f[4], salario, turno, f[7]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion: return
        id_user = self.tabla.item(seleccion)['values'][0]
        nombre = self.tabla.item(seleccion)['values'][1]

        if nombre == "admin":
            messagebox.showerror("Error", "No puedes eliminar al administrador principal.")
            return

        if messagebox.askyesno("Confirmar", f"¿Eliminar a '{nombre}'?"):
            try:
                conexion = self.conectar_db()
                cursor = conexion.cursor()
                cursor.execute("UPDATE users SET is_active = 0 WHERE user_id = %s", (id_user,))
                conexion.commit()
                self.cargar_datos()
            except Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            finally:
                if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuTrabajadores(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Trabajadores")
        self.geometry("350x350")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        tk.Label(self, text="Menú de Trabajadores", font=("Arial", 18, "bold"), bg="#EBF5FB", fg="#333333").pack(
            pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                      "relief": "flat"}

        tk.Button(self, text="Consultar trabajadores", **estilo_btn, command=lambda: ConsultarTrabajadores(self)).pack(
            pady=8)
        tk.Button(self, text="Insertar nuevo trabajador", **estilo_btn, command=lambda: InsertarTrabajador(self)).pack(
            pady=8)
        tk.Button(self, text="Eliminar Trabajador", **estilo_btn, command=lambda: EliminarTrabajador(self)).pack(pady=8)


# ==========================================
# MÓDULO DE PRODUCTOS (Separado como en PDF)
# ==========================================
class ConsultarProductos(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Lista de Productos")
        self.geometry("850x500")
        self.bg_color = "#EBF5FB"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Filtro Superior ---
        frame_filtro = tk.Frame(self, bg=self.bg_color)
        frame_filtro.pack(pady=15)
        tk.Label(frame_filtro, text="Filtrar por proveedor:", bg=self.bg_color, font=("Arial", 10)).pack(side="left",
                                                                                                         padx=5)
        self.combo_filtro = ttk.Combobox(frame_filtro, state="readonly", width=30)
        self.combo_filtro.pack(side="left")
        self.combo_filtro.bind("<<ComboboxSelected>>", self.cargar_datos)

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=5)

        columnas = ("ID", "Nombre", "Tipo", "Disponibilidad", "Precio Venta", "Proveedor")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 250, "Tipo": 100, "Disponibilidad": 100, "Precio Venta": 100, "Proveedor": 180}
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- Botón Cerrar (Ancho y azul) ---
        tk.Button(self, text="Cerrar", bg="#4A90E2", fg="white", font=("Arial", 10, "bold"), relief="flat",
                  command=self.destroy).pack(fill="x", padx=20, pady=15, ipady=5)

        self.cargar_filtros()
        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_filtros(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT name FROM suppliers WHERE is_active = 1")
            proveedores = ["Todos"] + [fila[0] for fila in cursor.fetchall()]
            self.combo_filtro['values'] = proveedores
            self.combo_filtro.current(0)
        except:
            pass

    def cargar_datos(self, event=None):
        filtro = self.combo_filtro.get()
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT p.product_id, p.product_name, c.category_name, p.current_stock, p.sale_price, s.name
                    FROM products p
                             LEFT JOIN categories c ON p.category_id = c.category_id
                             LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
                    WHERE p.is_active = 1 \
                    """
            params = ()
            if filtro != "Todos":
                query += " AND s.name = %s"
                params = (filtro,)
            cursor.execute(query, params)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ActualizarStock(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Actualizar Disponibilidad de Producto")
        self.geometry("850x550")
        self.bg_color = "#EBF5FB"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Controles Superiores ---
        frame_top = tk.Frame(self, bg=self.bg_color)
        frame_top.pack(pady=20)

        tk.Label(frame_top, text="Producto:", bg=self.bg_color, font=("Arial", 10)).grid(row=0, column=0, sticky="e",
                                                                                         padx=5, pady=5)
        self.combo_producto = ttk.Combobox(frame_top, state="readonly", width=40)
        self.combo_producto.grid(row=0, column=1, sticky="w", pady=5)

        tk.Label(frame_top, text="Cantidad a añadir:", bg=self.bg_color, font=("Arial", 10)).grid(row=1, column=0,
                                                                                                  sticky="e", padx=5,
                                                                                                  pady=5)
        self.entry_cantidad = tk.Entry(frame_top, width=20)
        self.entry_cantidad.grid(row=1, column=1, sticky="w", pady=5)

        # --- Tabla ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=5)

        columnas = ("ID", "Nombre", "Tipo", "Disponibilidad", "Precio Venta", "Proveedor")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 250, "Tipo": 100, "Disponibilidad": 100, "Precio Venta": 100, "Proveedor": 180}
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- Botón Verde (Ancho) ---
        tk.Button(self, text="Añadir Disponibilidad", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                  relief="flat", command=self.anadir_stock).pack(fill="x", padx=20, pady=15, ipady=5)

        self.cargar_combobox()
        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_combobox(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT product_id, product_name FROM products WHERE is_active = 1")
            productos = [f"{fila[0]} - {fila[1]}" for fila in cursor.fetchall()]
            self.combo_producto['values'] = productos
            if productos: self.combo_producto.current(0)
        except:
            pass

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT p.product_id, p.product_name, c.category_name, p.current_stock, p.sale_price, s.name
                    FROM products p
                             LEFT JOIN categories c ON p.category_id = c.category_id
                             LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
                    WHERE p.is_active = 1 \
                    """
            cursor.execute(query)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def anadir_stock(self):
        seleccion_prod = self.combo_producto.get()
        if not seleccion_prod:
            messagebox.showwarning("Aviso", "Selecciona un producto del menú desplegable.")
            return

        id_producto = seleccion_prod.split(" - ")[0]

        try:
            cantidad = int(self.entry_cantidad.get().strip())
            if cantidad <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa una cantidad válida (número entero positivo).")
            return

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("UPDATE products SET current_stock = current_stock + %s WHERE product_id = %s",
                           (cantidad, id_producto))
            conexion.commit()

            self.entry_cantidad.delete(0, tk.END)
            self.cargar_datos()
            messagebox.showinfo("Éxito", f"Se añadieron {cantidad} unidades correctamente.")
        except Error as e:
            messagebox.showerror("Error", f"No se pudo actualizar el stock:\n{e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class EliminarProducto(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Eliminar Producto")
        self.geometry("850x500")
        self.bg_color = "#EBF5FB"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(20, 10))

        columnas = ("ID", "Nombre", "Tipo", "Disponibilidad", "Precio Venta", "Proveedor")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 250, "Tipo": 100, "Disponibilidad": 100, "Precio Venta": 100, "Proveedor": 180}
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- Botones Inferiores ---
        frame_botones = tk.Frame(self, bg=self.bg_color)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="🗑 Eliminar producto seleccionado", bg="#D9534F", fg="white",
                  font=("Arial", 10, "bold"), relief="flat", width=30, command=self.eliminar).pack(pady=5)
        tk.Button(frame_botones, text="✖ Cerrar ventana", bg="#5BC0DE", fg="white", font=("Arial", 10, "bold"),
                  relief="flat", width=20, command=self.destroy).pack(pady=5)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT p.product_id, p.product_name, c.category_name, p.current_stock, p.sale_price, s.name
                    FROM products p
                             LEFT JOIN categories c ON p.category_id = c.category_id
                             LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
                    WHERE p.is_active = 1 \
                    """
            cursor.execute(query)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un producto de la tabla.")
            return

        id_producto = self.tabla.item(seleccion)['values'][0]
        nombre_producto = self.tabla.item(seleccion)['values'][1]

        if messagebox.askyesno("Confirmar", f"¿Seguro que deseas eliminar '{nombre_producto}' del catálogo?"):
            try:
                conexion = self.conectar_db()
                cursor = conexion.cursor()
                cursor.execute("UPDATE products SET is_active = 0 WHERE product_id = %s", (id_producto,))
                conexion.commit()
                self.cargar_datos()
            except Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            finally:
                if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuProductos(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Productos")
        self.geometry("350x350")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        tk.Label(self, text="Menú de Productos", font=("Arial", 18, "bold"), bg="#EBF5FB", fg="#333333").pack(pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                      "relief": "flat"}

        tk.Button(self, text="Consultar productos", **estilo_btn, command=lambda: ConsultarProductos(self)).pack(pady=8)
        tk.Button(self, text="Añadir stock", **estilo_btn, command=lambda: ActualizarStock(self)).pack(pady=8)
        tk.Button(self, text="Eliminar producto", **estilo_btn, command=lambda: EliminarProducto(self)).pack(pady=8)


## ==========================================
# MÓDULO DE PROVEEDORES (Separado como en PDF)
# ==========================================
class InsertarProveedor(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Insertar Proveedor")
        self.geometry("600x400")
        self.bg_color = "#F0F8FF" # Azul muy clarito
        self.configure(bg=self.bg_color)
        self.grab_set()

        main_frame = tk.Frame(self, bg=self.bg_color)
        main_frame.pack(expand=True, fill="both", padx=40, pady=20)

        fuente_lbl = ("Arial", 10)
        fuente_entry = ("Arial", 10)

        # --- Formulario ---
        tk.Label(main_frame, text="Nombre del Proveedor", bg=self.bg_color, font=fuente_lbl).grid(row=0, column=0, pady=10, sticky="e")
        self.entry_nombre = tk.Entry(main_frame, width=45, font=fuente_entry)
        self.entry_nombre.grid(row=0, column=1, padx=15, pady=10)

        tk.Label(main_frame, text="Número", bg=self.bg_color, font=fuente_lbl).grid(row=1, column=0, pady=10, sticky="e")
        self.entry_num = tk.Entry(main_frame, width=45, font=fuente_entry)
        self.entry_num.grid(row=1, column=1, padx=15, pady=10)

        tk.Label(main_frame, text="Correo", bg=self.bg_color, font=fuente_lbl).grid(row=2, column=0, pady=10, sticky="e")
        self.entry_correo = tk.Entry(main_frame, width=45, font=fuente_entry)
        self.entry_correo.grid(row=2, column=1, padx=15, pady=10)

        tk.Label(main_frame, text="Producto Suministrado", bg=self.bg_color, font=fuente_lbl).grid(row=3, column=0, pady=10, sticky="e")
        self.entry_prod = tk.Entry(main_frame, width=45, font=fuente_entry)
        self.entry_prod.grid(row=3, column=1, padx=15, pady=10)

        tk.Label(main_frame, text="Precio de Compra", bg=self.bg_color, font=fuente_lbl).grid(row=4, column=0, pady=10, sticky="e")
        self.entry_precio = tk.Entry(main_frame, width=45, font=fuente_entry)
        self.entry_precio.grid(row=4, column=1, padx=15, pady=10)

        tk.Label(main_frame, text="Tipo de Producto", bg=self.bg_color, font=fuente_lbl).grid(row=5, column=0, pady=10, sticky="e")
        self.combo_tipo = ttk.Combobox(main_frame, values=["Alimento", "Accesorio", "Medicina", "Higiene", "Juguete", "Habitat", "Otro"], state="readonly", width=42)
        self.combo_tipo.grid(row=5, column=1, padx=15, pady=10, sticky="w")
        self.combo_tipo.current(0)

        # --- Botón Azul Ancho ---
        tk.Button(main_frame, text="Guardar proveedor", bg="#337AB7", fg="white", font=("Arial", 10), relief="flat", command=self.guardar).grid(row=6, column=0, columnspan=2, pady=20, sticky="we")

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def guardar(self):
        nombre = self.entry_nombre.get().strip()
        num = self.entry_num.get().strip()
        correo = self.entry_correo.get().strip()
        prod = self.entry_prod.get().strip()
        precio = self.entry_precio.get().strip()
        tipo = self.combo_tipo.get()

        if not nombre:
            messagebox.showwarning("Aviso", "El Nombre del proveedor es obligatorio.")
            return

        if not precio: precio = 0

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = "INSERT INTO suppliers (name, phone, email, producto, precio, tipo_producto) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (nombre, num, correo, prod, float(precio), tipo))
            conexion.commit()
            messagebox.showinfo("Éxito", "Proveedor registrado correctamente.")
            self.destroy()
        except Error as e:
            messagebox.showerror("Error", f"No se pudo guardar:\n{e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ConsultarProveedores(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Consulta de Proveedores")
        self.geometry("900x450")
        self.bg_color = "#F0F8FF"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("ID", "Nombre", "Número", "Correo", "Producto", "Precio")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 200, "Número": 120, "Correo": 200, "Producto": 220, "Precio": 80}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT supplier_id, name, phone, email, producto, precio FROM suppliers WHERE is_active = 1")
            for f in cursor.fetchall():
                precio = f[5] if f[5] else 0.0
                self.tabla.insert("", tk.END, values=(f[0], f[1], f[2], f[3], f[4], f"{precio:.1f}"))
        except: pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class EliminarProveedor(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Eliminar Proveedor")
        self.geometry("900x450")
        self.bg_color = "#F0F8FF"
        self.configure(bg=self.bg_color)
        self.grab_set()

        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(20, 10))

        columnas = ("ID", "Nombre", "Número", "Correo", "Producto", "Precio")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 200, "Número": 120, "Correo": 200, "Producto": 220, "Precio": 80}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        tk.Button(self, text="Eliminar proveedor seleccionado", bg="#4A90E2", fg="white", font=("Arial", 11), relief="flat", command=self.eliminar).pack(fill="x", padx=20, pady=15, ipady=5)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT supplier_id, name, phone, email, producto, precio FROM suppliers WHERE is_active = 1")
            for f in cursor.fetchall():
                precio = f[5] if f[5] else 0.0
                self.tabla.insert("", tk.END, values=(f[0], f[1], f[2], f[3], f[4], f"{precio:.1f}"))
        except: pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion: return
        id_prov = self.tabla.item(seleccion)['values'][0]
        nombre = self.tabla.item(seleccion)['values'][1]

        if messagebox.askyesno("Confirmar", f"¿Eliminar al proveedor '{nombre}'?"):
            try:
                conexion = self.conectar_db()
                cursor = conexion.cursor()
                cursor.execute("UPDATE suppliers SET is_active = 0 WHERE supplier_id = %s", (id_prov,))
                conexion.commit()
                self.cargar_datos()
            except Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            finally:
                if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuProveedores(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Proveedor")
        self.geometry("350x350")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        tk.Label(self, text="Menú de Proveedor", font=("Arial", 18, "bold"), bg="#EBF5FB", fg="#333333").pack(pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10, "relief": "flat"}

        tk.Button(self, text="Consultar proveedores", **estilo_btn, command=lambda: ConsultarProveedores(self)).pack(pady=8)
        tk.Button(self, text="Insertar proveedor", **estilo_btn, command=lambda: InsertarProveedor(self)).pack(pady=8)
        tk.Button(self, text="Eliminar proveedor", **estilo_btn, command=lambda: EliminarProveedor(self)).pack(pady=8)

# ==========================================
# MÓDULO DE CLIENTES (Separado como en PDF)
# ==========================================
class InsertarCliente(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Insertar Cliente")
        self.geometry("600x350")
        self.bg_color = "#EEF4FC"  # Azul muy pálido exacto de la captura
        self.configure(bg=self.bg_color)
        self.grab_set()

        # Contenedor central
        main_frame = tk.Frame(self, bg=self.bg_color)
        main_frame.pack(expand=True)

        fuente_lbl = ("Arial", 12, "bold")

        # --- Formulario ---
        frame_form = tk.Frame(main_frame, bg=self.bg_color)
        frame_form.pack(pady=20)

        tk.Label(frame_form, text="Nombre", bg=self.bg_color, font=fuente_lbl).grid(row=0, column=0, padx=20, pady=15,
                                                                                    sticky="e")
        self.entry_nombre = tk.Entry(frame_form, width=35, font=("Arial", 11), relief="flat")
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=15)

        tk.Label(frame_form, text="Correo", bg=self.bg_color, font=fuente_lbl).grid(row=1, column=0, padx=20, pady=15,
                                                                                    sticky="e")
        self.entry_correo = tk.Entry(frame_form, width=35, font=("Arial", 11), relief="flat")
        self.entry_correo.grid(row=1, column=1, padx=10, pady=15)

        tk.Label(frame_form, text="Teléfono", bg=self.bg_color, font=fuente_lbl).grid(row=2, column=0, padx=20, pady=15,
                                                                                      sticky="e")
        self.entry_tel = tk.Entry(frame_form, width=35, font=("Arial", 11), relief="flat")
        self.entry_tel.grid(row=2, column=1, padx=10, pady=15)

        # --- Botones ---
        tk.Button(main_frame, text="💾 Guardar cliente", bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), width=20,
                  relief="flat", command=self.guardar).pack(pady=5)
        tk.Button(main_frame, text="✖ Cerrar ventana", bg="#F44336", fg="white", font=("Arial", 11, "bold"), width=20,
                  relief="flat", command=self.destroy).pack(pady=5)

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def guardar(self):
        nombre = self.entry_nombre.get().strip()
        correo = self.entry_correo.get().strip()
        tel = self.entry_tel.get().strip()

        if not nombre:
            messagebox.showwarning("Aviso", "El nombre del cliente es obligatorio.")
            return

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO clientes (nombre, correo, telefono) VALUES (%s, %s, %s)", (nombre, correo, tel))
            conexion.commit()
            messagebox.showinfo("Éxito", "Cliente registrado correctamente.")
            self.entry_nombre.delete(0, tk.END)
            self.entry_correo.delete(0, tk.END)
            self.entry_tel.delete(0, tk.END)
        except Error as e:
            messagebox.showerror("Error", f"No se pudo guardar:\n{e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ConsultarClientes(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Lista de Clientes")
        self.geometry("750x450")
        self.bg_color = "#F4EEF8"  # Ligero tono lavanda de tu captura
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=30, pady=40)

        columnas = ("ID", "Nombre", "Correo", "Teléfono", "Compras")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 50, "Nombre": 250, "Correo": 150, "Teléfono": 120, "Compras": 80}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT cliente_id, nombre, correo, telefono, compras FROM clientes WHERE is_active = 1")
            for fila in cursor.fetchall():
                # Reemplazamos los valores nulos o vacíos con "----" como en tu imagen
                correo = fila[2] if fila[2] else "----"
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], correo, fila[3], fila[4]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class EliminarCliente(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Eliminar Cliente")
        self.geometry("750x500")
        self.bg_color = "#F4EEF8"
        self.configure(bg=self.bg_color)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=self.bg_color)
        frame_tabla.pack(fill="both", expand=True, padx=30, pady=(40, 10))

        columnas = ("ID", "Nombre", "Correo", "Teléfono", "Compras")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 50, "Nombre": 250, "Correo": 150, "Teléfono": 120, "Compras": 80}

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- Botón Inferior ---
        tk.Button(self, text="🗑 Eliminar Cliente Seleccionado", bg="#F44336", fg="white", font=("Arial", 11, "bold"),
                  relief="flat", padx=15, pady=5, command=self.eliminar).pack(pady=20)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT cliente_id, nombre, correo, telefono, compras FROM clientes WHERE is_active = 1")
            for fila in cursor.fetchall():
                correo = fila[2] if fila[2] else "----"
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], correo, fila[3], fila[4]))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un cliente de la tabla.")
            return

        id_cliente = self.tabla.item(seleccion)['values'][0]
        nombre_cliente = self.tabla.item(seleccion)['values'][1]

        if messagebox.askyesno("Confirmar", f"¿Seguro que deseas eliminar a '{nombre_cliente}'?"):
            try:
                conexion = self.conectar_db()
                cursor = conexion.cursor()
                cursor.execute("UPDATE clientes SET is_active = 0 WHERE cliente_id = %s", (id_cliente,))
                conexion.commit()
                self.cargar_datos()
            except Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            finally:
                if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuClientes(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Clientes")
        self.geometry("350x350")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        tk.Label(self, text="Menú de Clientes", font=("Arial", 18, "bold"), bg="#EBF5FB", fg="#333333").pack(pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                      "relief": "flat"}

        tk.Button(self, text="Consultar clientes", **estilo_btn, command=lambda: ConsultarClientes(self)).pack(pady=8)
        tk.Button(self, text="Insertar nuevo cliente", **estilo_btn, command=lambda: InsertarCliente(self)).pack(pady=8)
        tk.Button(self, text="Eliminar cliente", **estilo_btn, command=lambda: EliminarCliente(self)).pack(pady=8)


# ==========================================
# MÓDULO DE MASCOTAS (Idéntico a las capturas)
# ==========================================
class InsertarMascota(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Insertar Mascotas")
        self.geometry("550x380")

        # Color crema extraído de tu captura
        bg_crema = "#FFF5E1"
        self.configure(bg=bg_crema)
        self.grab_set()

        # Contenedor principal para centrar todo
        main_frame = tk.Frame(self, bg=bg_crema)
        main_frame.pack(expand=True)

        fuente_lbl = ("Arial", 10)

        # --- Formulario ---
        frame_form = tk.Frame(main_frame, bg=bg_crema)
        frame_form.pack(pady=(0, 15))

        tk.Label(frame_form, text="Nombre", bg=bg_crema, font=fuente_lbl).grid(row=0, column=0, padx=15, pady=10,
                                                                               sticky="e")
        self.entry_nombre = tk.Entry(frame_form, width=28, font=fuente_lbl, relief="flat")
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(frame_form, text="Tipo", bg=bg_crema, font=fuente_lbl).grid(row=1, column=0, padx=15, pady=10,
                                                                             sticky="e")
        self.entry_tipo = tk.Entry(frame_form, width=28, font=fuente_lbl, relief="flat")
        self.entry_tipo.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(frame_form, text="Idcliente", bg=bg_crema, font=fuente_lbl).grid(row=2, column=0, padx=15, pady=10,
                                                                                  sticky="e")
        self.entry_cliente = tk.Entry(frame_form, width=28, font=fuente_lbl, relief="flat")
        self.entry_cliente.grid(row=2, column=1, padx=10, pady=10)

        # --- Botones ---
        tk.Button(main_frame, text="💾 Guardar", bg="#FF8C00", fg="white", font=("Arial", 10, "bold"), width=15,
                  relief="flat", command=self.guardar).pack(pady=5)

        tk.Button(main_frame, text="Consultar Clientes 🤓", bg="#FF8C00", fg="white", font=("Arial", 10, "bold"),
                  width=22, relief="flat").pack(pady=5)

        # Botón cerrar con contorno y color durazno claro
        tk.Button(main_frame, text="✖ Cerrar ventana", bg="#FFE4B5", fg="black", font=("Arial", 10, "bold"), width=18,
                  relief="solid", bd=1, command=self.destroy).pack(pady=5)

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def guardar(self):
        nombre = self.entry_nombre.get().strip()
        tipo = self.entry_tipo.get().strip()
        id_cliente = self.entry_cliente.get().strip()

        if not nombre or not id_cliente:
            messagebox.showwarning("Aviso", "El Nombre y el Idcliente son obligatorios.")
            return

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO mascotas (nombre, tipo, cliente_id) VALUES (%s, %s, %s)",
                           (nombre, tipo, id_cliente))
            conexion.commit()
            messagebox.showinfo("Éxito", "Mascota registrada correctamente.")
            self.entry_nombre.delete(0, tk.END)
            self.entry_tipo.delete(0, tk.END)
            self.entry_cliente.delete(0, tk.END)
        except Error as e:
            messagebox.showerror("Error", f"Verifica que el ID del cliente exista.\nDetalle: {e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ConsultarMascotas(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Lista de mascotas")
        self.geometry("650x450")
        bg_azul = "#EBF5FB"  # Azul claro exacto de la captura
        self.configure(bg=bg_azul)
        self.grab_set()

        # --- Filtro superior ---
        frame_filtro = tk.Frame(self, bg=bg_azul)
        frame_filtro.pack(pady=15)
        tk.Label(frame_filtro, text="Filtrar por cliente:", bg=bg_azul, font=("Arial", 9)).pack(side="top", pady=2)
        self.combo_filtro = ttk.Combobox(frame_filtro, state="readonly", width=18)
        self.combo_filtro.pack(side="top")
        self.combo_filtro.bind("<<ComboboxSelected>>", self.cargar_datos)

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=bg_azul)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        columnas = ("ID", "Nombre", "Tipo", "Nombre Del Cliente")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 150, "Tipo": 150, "Nombre Del Cliente": 220}
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        # Barra lateral (Scrollbar)
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        self.cargar_filtros()
        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_filtros(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT nombre FROM clientes WHERE is_active = 1")
            clientes = ["Todos"] + [fila[0] for fila in cursor.fetchall()]
            self.combo_filtro['values'] = clientes
            self.combo_filtro.current(0)
        except:
            pass

    def cargar_datos(self, event=None):
        filtro = self.combo_filtro.get()
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = "SELECT m.mascota_id, m.nombre, m.tipo, c.nombre FROM mascotas m LEFT JOIN clientes c ON m.cliente_id = c.cliente_id WHERE m.is_active = 1"
            params = ()
            if filtro != "Todos":
                query += " AND c.nombre = %s"
                params = (filtro,)
            cursor.execute(query, params)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=fila)
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class EliminarMascota(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Eliminar Mascota")
        self.geometry("650x450")
        bg_azul = "#EBF5FB"
        self.configure(bg=bg_azul)
        self.grab_set()

        # --- Tabla con Scrollbar ---
        frame_tabla = tk.Frame(self, bg=bg_azul)
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("ID", "Nombre", "Tipo", "Nombre Del Cliente")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        anchos = {"ID": 40, "Nombre": 150, "Tipo": 150, "Nombre Del Cliente": 220}
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- Filtro abajo ---
        frame_filtro = tk.Frame(self, bg=bg_azul)
        frame_filtro.pack(pady=5)
        tk.Label(frame_filtro, text="Filtrar por cliente:", bg=bg_azul, font=("Arial", 10)).pack(side="left", padx=5)
        self.combo_filtro = ttk.Combobox(frame_filtro, state="readonly", width=18)
        self.combo_filtro.pack(side="left")
        self.combo_filtro.bind("<<ComboboxSelected>>", self.cargar_datos)

        # --- Botón azul ---
        tk.Button(self, text="Eliminar Mascota Seleccionada", bg="#0078D7", fg="white", font=("Arial", 10, "bold"),
                  relief="flat", padx=10, command=self.eliminar).pack(pady=(15, 20))

        self.cargar_filtros()
        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_filtros(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT nombre FROM clientes WHERE is_active = 1")
            clientes = ["Todos"] + [fila[0] for fila in cursor.fetchall()]
            self.combo_filtro['values'] = clientes
            self.combo_filtro.current(0)
        except:
            pass

    def cargar_datos(self, event=None):
        filtro = self.combo_filtro.get()
        for row in self.tabla.get_children(): self.tabla.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = "SELECT m.mascota_id, m.nombre, m.tipo, c.nombre FROM mascotas m LEFT JOIN clientes c ON m.cliente_id = c.cliente_id WHERE m.is_active = 1"
            params = ()
            if filtro != "Todos":
                query += " AND c.nombre = %s"
                params = (filtro,)
            cursor.execute(query, params)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=fila)
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una mascota de la tabla.")
            return
        id_mascota = self.tabla.item(seleccion)['values'][0]
        nombre = self.tabla.item(seleccion)['values'][1]

        if messagebox.askyesno("Confirmar", f"¿Estás seguro de eliminar a la mascota '{nombre}'?"):
            try:
                conexion = self.conectar_db()
                cursor = conexion.cursor()
                cursor.execute("UPDATE mascotas SET is_active = 0 WHERE mascota_id = %s", (id_mascota,))
                conexion.commit()
                self.cargar_datos()
            except Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            finally:
                if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuMascotas(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Mascotas")
        self.geometry("350x350")
        self.configure(bg="#f2f6fc")
        self.grab_set()

        tk.Label(self, text="Menú de Mascotas", font=("Arial", 18, "bold"), bg="#f2f6fc", fg="#333333").pack(pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                      "relief": "flat"}

        # Conectamos cada botón a su ventana específica
        tk.Button(self, text="Consultar mascotas", **estilo_btn, command=lambda: ConsultarMascotas(self)).pack(pady=8)
        tk.Button(self, text="Insertar nueva mascota", **estilo_btn, command=lambda: InsertarMascota(self)).pack(pady=8)
        tk.Button(self, text="Eliminar mascota", **estilo_btn, command=lambda: EliminarMascota(self)).pack(pady=8)


class ModuloMascotas(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Mascotas - Jenny & Jack")
        self.geometry("400x200")
        tk.Label(self, text="🐾 Módulo de Mascotas\n\n(Estructura base lista para programar)", font=("Arial", 12)).pack(
            pady=60)


# ==========================================
# MÓDULO DE VENTAS (Separado como en PDF)
# ==========================================
class RegistrarVenta(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Registrar venta")
        self.geometry("900x700")
        self.bg_color = "#EBF5FB"  # Azul claro del PDF
        self.configure(bg=self.bg_color)
        self.grab_set()

        self.carrito = []
        self.total_venta = 0.0

        # --- Top Frame (Cliente y Pago) ---
        frame_top = tk.Frame(self, bg=self.bg_color)
        frame_top.pack(fill="x", pady=10, padx=20)

        # Fila 1: Cliente
        tk.Label(frame_top, text="Cliente:", bg=self.bg_color, font=("Arial", 10)).grid(row=0, column=0, sticky="e",
                                                                                        padx=5)
        self.combo_cliente = ttk.Combobox(frame_top, state="readonly", width=40)
        self.combo_cliente.grid(row=0, column=1, pady=5)

        tk.Button(frame_top, text="Registrar Cliente", bg="#5b9bd5", fg="white", relief="flat",
                  command=self.abrir_registro_cliente).grid(row=0, column=2, padx=20)

        # Fila 2: Método de pago
        tk.Label(frame_top, text="Método de pago:", bg=self.bg_color, font=("Arial", 10)).grid(row=1, column=0,
                                                                                               sticky="e", padx=5)
        self.combo_pago = ttk.Combobox(frame_top, values=["Efectivo", "Tarjeta", "Transferencia"], state="readonly",
                                       width=20)
        self.combo_pago.grid(row=1, column=1, sticky="w", pady=5)
        self.combo_pago.current(0)

        # --- Tabla Productos Disponibles ---
        tk.Label(self, text="Productos disponibles:", bg=self.bg_color, font=("Arial", 10, "bold")).pack(pady=(10, 0))

        col_prod = ("ID", "Nombre", "Tipo", "Disponible", "Precio")
        self.tabla_prod = ttk.Treeview(self, columns=col_prod, show="headings", height=6)
        anchos_p = {"ID": 40, "Nombre": 300, "Tipo": 100, "Disponible": 80, "Precio": 80}
        for col in col_prod:
            self.tabla_prod.heading(col, text=col)
            self.tabla_prod.column(col, anchor="center", width=anchos_p[col])
        self.tabla_prod.pack(fill="x", padx=40, pady=5)

        # --- Frame Medio (Cantidad y Agregar) ---
        frame_medio = tk.Frame(self, bg=self.bg_color)
        frame_medio.pack(pady=5)

        tk.Label(frame_medio, text="Cantidad", bg=self.bg_color, font=("Arial", 10)).pack(side="left", padx=5)
        self.entry_cant = tk.Entry(frame_medio, width=10)
        self.entry_cant.pack(side="left", padx=5)
        self.entry_cant.insert(0, "1")

        tk.Button(frame_medio, text="Agregar producto", bg="#5b9bd5", fg="white", relief="flat",
                  command=self.agregar_al_carrito).pack(side="left", padx=20)

        # --- Tabla Carrito ---
        tk.Label(self, text="Carrito de venta:", bg=self.bg_color, font=("Arial", 10, "bold")).pack(pady=(10, 0))

        col_car = ("Nombre", "Cantidad", "Precio", "Subtotal")
        self.tabla_car = ttk.Treeview(self, columns=col_car, show="headings", height=5)
        anchos_c = {"Nombre": 350, "Cantidad": 80, "Precio": 100, "Subtotal": 100}
        for col in col_car:
            self.tabla_car.heading(col, text=col)
            self.tabla_car.column(col, anchor="center", width=anchos_c[col])
        self.tabla_car.pack(fill="x", padx=40, pady=5)

        # --- Frame Inferior (Total, Eliminar y Finalizar) ---
        frame_inf = tk.Frame(self, bg=self.bg_color)
        frame_inf.pack(fill="x", padx=40, pady=5)

        tk.Button(frame_inf, text="Eliminar del carrito", bg="#5b9bd5", fg="white", relief="flat",
                  command=self.eliminar_del_carrito).pack(side="right")

        self.lbl_total = tk.Label(self, text="Total: $ 0.0", font=("Arial", 12, "bold"), bg=self.bg_color)
        self.lbl_total.pack(pady=10)

        tk.Button(self, text="Finalizar compra", bg="#5b9bd5", fg="white", font=("Arial", 11, "bold"), relief="flat",
                  width=20, command=self.finalizar_compra).pack(pady=5)

        self.cargar_clientes()
        self.cargar_productos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def abrir_registro_cliente(self):
        # Llama a la ventana de insertar cliente que ya tenías programada
        InsertarCliente(self)  # Asumiendo que le pusiste así, o cambias el nombre al correcto

    def cargar_clientes(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT cliente_id, nombre FROM clientes WHERE is_active = 1")
            clientes = [f"{fila[0]} - {fila[1]}" for fila in cursor.fetchall()]
            self.combo_cliente['values'] = clientes
            if clientes: self.combo_cliente.current(0)
        except:
            pass

    def cargar_productos(self):
        for row in self.tabla_prod.get_children(): self.tabla_prod.delete(row)
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute(
                "SELECT p.product_id, p.product_name, c.category_name, p.current_stock, p.sale_price FROM products p LEFT JOIN categories c ON p.category_id = c.category_id WHERE p.is_active = 1 AND p.current_stock > 0")
            for fila in cursor.fetchall():
                self.tabla_prod.insert("", tk.END, values=fila)
        except:
            pass

    def agregar_al_carrito(self):
        seleccion = self.tabla_prod.selection()
        if not seleccion: return
        try:
            cantidad = int(self.entry_cant.get())
            if cantidad <= 0: raise ValueError
        except:
            return

        item = self.tabla_prod.item(seleccion)['values']
        id_prod, nombre, stock, precio = item[0], item[1], item[3], float(item[4])

        if cantidad > stock:
            messagebox.showerror("Stock", f"Solo hay {stock} disponibles.")
            return

        subtotal = cantidad * precio
        # Guardamos el ID oculto para la base de datos
        id_fila = self.tabla_car.insert("", tk.END, values=(nombre, cantidad, precio, subtotal))
        self.carrito.append({"id_fila": id_fila, "id_prod": id_prod, "cantidad": cantidad, "subtotal": subtotal})

        self.total_venta += subtotal
        self.lbl_total.config(text=f"Total: $ {self.total_venta:.1f}")

    def eliminar_del_carrito(self):
        seleccion = self.tabla_car.selection()
        if not seleccion: return
        id_fila = seleccion[0]

        for item in self.carrito:
            if item["id_fila"] == id_fila:
                self.total_venta -= item["subtotal"]
                self.carrito.remove(item)
                break

        self.tabla_car.delete(id_fila)
        self.lbl_total.config(text=f"Total: $ {self.total_venta:.1f}")

    def finalizar_compra(self):
        if not self.carrito: return
        if not self.combo_cliente.get(): return

        cliente_id = self.combo_cliente.get().split(" - ")[0]  # Extrae solo el número
        metodo = self.combo_pago.get()

        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()

            # Insertar en sales (user_id 1 provisional)
            query_venta = "INSERT INTO sales (session_id, user_id, cliente_id, subtotal, total_tax, total_amount, payment_method) VALUES (1, 1, %s, %s, 0, %s, %s)"
            cursor.execute(query_venta, (cliente_id, self.total_venta, self.total_venta, metodo))
            venta_id = cursor.lastrowid

            for prod in self.carrito:
                cursor.execute(
                    "INSERT INTO sale_details (sale_id, product_id, quantity, unit_price, tax_amount) VALUES (%s, %s, %s, 0, 0)",
                    (venta_id, prod["id_prod"], prod["cantidad"]))

            conexion.commit()
            messagebox.showinfo("Éxito", "Venta registrada con éxito")
            self.destroy()  # Cierra la ventana tras cobrar
        except Error as e:
            messagebox.showerror("Error", f"No se pudo completar:\n{e}")
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ConsultarVentas(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Consulta de Ventas")
        self.geometry("850x500")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        # --- Filtros Centrales ---
        frame_filtros = tk.Frame(self, bg="#EBF5FB")
        frame_filtros.pack(pady=15)

        tk.Label(frame_filtros, text="Filtrar por Trabajador:", bg="#EBF5FB", font=("Arial", 9)).pack()
        self.combo_trabajador = ttk.Combobox(frame_filtros, state="readonly", width=30)
        self.combo_trabajador.pack(pady=(0, 10))

        tk.Label(frame_filtros, text="Filtrar por Cliente:", bg="#EBF5FB", font=("Arial", 9)).pack()
        self.combo_cliente = ttk.Combobox(frame_filtros, state="readonly", width=30)
        self.combo_cliente.pack()

        # --- Tabla ---
        col_ventas = ("ID", "Fecha", "Hora", "Método de Pago", "Monto Total", "Cliente", "Trabajador")
        self.tabla = ttk.Treeview(self, columns=col_ventas, show="headings", height=10)
        anchos = {"ID": 30, "Fecha": 80, "Hora": 80, "Método de Pago": 120, "Monto Total": 100, "Cliente": 180,
                  "Trabajador": 180}
        for col in col_ventas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])
        self.tabla.pack(fill="both", expand=True, padx=20, pady=10)

        # --- Bottom ---
        self.lbl_total = tk.Label(self, text="Total general de ventas: $0.00", font=("Arial", 10, "bold"), bg="#EBF5FB")
        self.lbl_total.pack(pady=5)

        tk.Button(self, text="Filtrar Ventas", bg="#5b9bd5", fg="white", relief="flat", command=self.cargar_datos).pack(
            pady=10)

        self.cargar_listas()
        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_listas(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            cursor.execute("SELECT username FROM users")
            self.combo_trabajador['values'] = ["Todos"] + [f[0] for f in cursor.fetchall()]
            self.combo_trabajador.current(0)

            cursor.execute("SELECT nombre FROM clientes")
            self.combo_cliente['values'] = ["Todos"] + [f[0] for f in cursor.fetchall()]
            self.combo_cliente.current(0)
        except:
            pass

    def cargar_datos(self):
        for row in self.tabla.get_children(): self.tabla.delete(row)
        total_acumulado = 0.0
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT s.sale_id, DATE (s.sale_date), TIME (s.sale_date), s.payment_method, s.total_amount, c.nombre, u.username
                    FROM sales s
                        LEFT JOIN clientes c \
                    ON s.cliente_id = c.cliente_id
                        LEFT JOIN users u ON s.user_id = u.user_id
                    WHERE 1=1 \
                    """
            params = []
            if self.combo_trabajador.get() != "Todos":
                query += " AND u.username = %s"
                params.append(self.combo_trabajador.get())
            if self.combo_cliente.get() != "Todos":
                query += " AND c.nombre = %s"
                params.append(self.combo_cliente.get())

            query += " ORDER BY s.sale_id DESC"
            cursor.execute(query, tuple(params))

            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5], fila[6]))
                total_acumulado += float(fila[4])

            self.lbl_total.config(text=f"Total general de ventas: ${total_acumulado:.2f}")
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class ProductosMasVendidos(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Productos Más Vendidos")
        self.geometry("700x400")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        col_top = ("ID Producto", "Nombre del Producto", "Cantidad Vendida", "Total Recaudado ($)")
        self.tabla = ttk.Treeview(self, columns=col_top, show="headings")
        anchos = {"ID Producto": 80, "Nombre del Producto": 350, "Cantidad Vendida": 120, "Total Recaudado ($)": 130}
        for col in col_top:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=anchos[col])

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y", pady=20)
        self.tabla.pack(side="left", fill="both", expand=True, padx=(20, 0), pady=20)

        self.cargar_datos()

    def conectar_db(self):
        return mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

    def cargar_datos(self):
        try:
            conexion = self.conectar_db()
            cursor = conexion.cursor()
            query = """
                    SELECT p.product_id, \
                           p.product_name, \
                           SUM(sd.quantity)                as cantidad, \
                           SUM(sd.quantity * p.sale_price) as total
                    FROM sale_details sd
                             JOIN products p ON sd.product_id = p.product_id
                    GROUP BY p.product_id
                    ORDER BY cantidad DESC \
                    """
            cursor.execute(query)
            for fila in cursor.fetchall():
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], f"${fila[3]:.2f}"))
        except:
            pass
        finally:
            if 'conexion' in locals() and conexion.is_connected(): cursor.close(); conexion.close()


class SubMenuVentas(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestión de Ventas")
        self.geometry("350x350")
        self.configure(bg="#EBF5FB")
        self.grab_set()

        tk.Label(self, text="Menú de Ventas", font=("Arial", 18, "bold"), bg="#EBF5FB", fg="#333333").pack(pady=30)
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                      "relief": "flat"}

        tk.Button(self, text="Registrar venta", **estilo_btn, command=lambda: RegistrarVenta(self)).pack(pady=8)
        tk.Button(self, text="Consultar ventas", **estilo_btn, command=lambda: ConsultarVentas(self)).pack(pady=8)
        tk.Button(self, text="Consultar productos\nmas vendidos", **estilo_btn,
                  command=lambda: ProductosMasVendidos(self)).pack(pady=8)


# ==========================================
# MENÚS SECUNDARIOS (Plantilla exacta al PDF)
# ==========================================
class SubMenu(tk.Toplevel):
    def __init__(self, parent, titulo_ventana, titulo_label, btn1_txt, btn2_txt, btn3_txt, comando_abrir_modulo):
        super().__init__(parent)
        self.title(titulo_ventana)
        self.geometry("350x350")
        self.configure(bg="#f2f6fc")  # Fondo azul muy clarito
        self.grab_set()

        # Título grande en negritas
        tk.Label(self, text=titulo_label, font=("Arial", 18, "bold"), bg="#f2f6fc", fg="#333333").pack(pady=30)

        # Estilo idéntico a la captura (Botones azules, texto blanco, sin bordes 3D)
        estilo_btn_azul = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 25, "pady": 10,
                           "relief": "flat"}

        # Por ahora, los tres botones abrirán nuestra ventana unificada de gestión
        tk.Button(self, text=btn1_txt, **estilo_btn_azul, command=comando_abrir_modulo).pack(pady=8)
        tk.Button(self, text=btn2_txt, **estilo_btn_azul, command=comando_abrir_modulo).pack(pady=8)
        tk.Button(self, text=btn3_txt, **estilo_btn_azul, command=comando_abrir_modulo).pack(pady=8)


# ==========================================
# MENÚ PRINCIPAL (Rediseñado como en el PDF)
# ==========================================
class MenuPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Menú Principal - Dueño")
        self.geometry("600x450")  # Ventana más ancha
        self.configure(bg="#f2f6fc")

        tk.Label(self, text="Bienvenido", font=("Arial", 14, "bold"), bg="#f2f6fc", fg="#333333").pack(pady=20)

        # Estilo de botones del menú principal
        estilo_btn = {"bg": "#5b9bd5", "fg": "white", "font": ("Arial", 11, "bold"), "width": 30, "pady": 6,
                      "relief": "flat"}

        # Botones sin emojis y en el orden del PDF
        tk.Button(self, text="Venta", **estilo_btn, command=self.menu_ventas).pack(pady=4)
        tk.Button(self, text="Producto", **estilo_btn, command=self.menu_productos).pack(pady=4)
        tk.Button(self, text="Cliente", **estilo_btn, command=self.menu_clientes).pack(pady=4)
        tk.Button(self, text="Mascota", **estilo_btn, command=self.menu_mascotas).pack(pady=4)
        tk.Button(self, text="Trabajador", **estilo_btn, command=self.menu_trabajadores).pack(pady=4)
        tk.Button(self, text="Proveedor", **estilo_btn, command=self.menu_proveedores).pack(pady=4)

        # Botón de cerrar sesión también en azul
        tk.Button(self, text="Cerrar sesión", **estilo_btn, command=self.cerrar_sesion).pack(pady=4)

    # --- Funciones que abren los submenús ---
    def menu_ventas(self):
        SubMenuVentas(self)

    def menu_productos(self):
        SubMenuProductos(self)

    def menu_clientes(self):
        SubMenuClientes(self)



    def menu_mascotas(self):
        SubMenuMascotas(self)

    def menu_trabajadores(self):
        SubMenuTrabajadores(self)

    def menu_proveedores(self):
        SubMenuProveedores(self)

    def cerrar_sesion(self):
        self.destroy()
        Login().mainloop()


class Login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login - Jenny & Jack")
        self.geometry("400x580")

        # Paleta de colores extraída de tu diseño
        bg_crema = "#FFF8E7"
        bg_input = "#FADCB3"  # Durazno para las cajas de texto
        color_btn = "#F27830"  # Naranja fuerte del botón
        color_texto = "#333333"  # Letra oscura

        self.configure(bg=bg_crema)

        # Contenedor principal para dar márgenes a los lados
        main_frame = tk.Frame(self, bg=bg_crema)
        main_frame.pack(expand=True, fill="both", padx=40, pady=20)

        # --- LOGO Y TÍTULOS ---
        tk.Label(main_frame, text="🐶🐱", font=("Arial", 40), bg=bg_crema).pack(pady=(10, 0))
        tk.Label(main_frame, text="JENNY & JACK", font=("Arial", 18, "bold"), fg="#E68A2E", bg=bg_crema).pack()
        tk.Label(main_frame, text="TIENDA DE MASCOTAS", font=("Arial", 8), fg="#888888", bg=bg_crema).pack(pady=(0, 15))

        tk.Label(main_frame, text="HOLA DE NUEVO, ¡AMIGO MASCOTA!", font=("Arial", 11, "bold"), fg=color_texto,
                 bg=bg_crema).pack(pady=(15, 15))

        # --- CAJA DE USUARIO (Simulando pastilla redondeada) ---
        frame_user = tk.Frame(main_frame, bg=bg_input, highlightbackground=color_texto, highlightthickness=1)
        frame_user.pack(fill="x", pady=8, ipady=5)

        tk.Label(frame_user, text="🐾", font=("Arial", 12), bg=bg_input, fg=color_texto).pack(side="left", padx=(10, 5))
        self.entry_usuario = tk.Entry(frame_user, bg=bg_input, fg=color_texto, font=("Arial", 11), bd=0,
                                      insertbackground=color_texto)
        self.entry_usuario.pack(side="left", fill="x", expand=True, padx=5)

        # --- CAJA DE CONTRASEÑA ---
        frame_pass = tk.Frame(main_frame, bg=bg_input, highlightbackground=color_texto, highlightthickness=1)
        frame_pass.pack(fill="x", pady=8, ipady=5)

        tk.Label(frame_pass, text="🔒", font=("Arial", 12), bg=bg_input, fg=color_texto).pack(side="left", padx=(10, 5))
        self.entry_pass = tk.Entry(frame_pass, bg=bg_input, fg=color_texto, font=("Arial", 11), bd=0, show="*",
                                   insertbackground=color_texto)
        self.entry_pass.pack(side="left", fill="x", expand=True, padx=5)
        tk.Label(frame_pass, text="👁", font=("Arial", 11), bg=bg_input, fg=color_texto).pack(side="right", padx=(5, 10))

        # --- RECORDARME ---
        frame_check = tk.Frame(main_frame, bg=bg_crema)
        frame_check.pack(fill="x", pady=5)
        self.var_recordar = tk.IntVar()
        tk.Checkbutton(frame_check, text="Recordarme 🐾", variable=self.var_recordar, bg=bg_crema,
                       activebackground=bg_crema, fg=color_texto, font=("Arial", 9)).pack(side="left")

        # --- BOTÓN INICIAR SESIÓN ---
        tk.Button(main_frame, text="¡A COMPRAR!\nINICIAR SESIÓN", bg=color_btn, fg="white", font=("Arial", 12, "bold"),
                  relief="flat", pady=8, command=self.validar_login).pack(fill="x", pady=15)

        # --- LINKS ---
        tk.Label(main_frame, text="¿Olvidé mi contraseña?", font=("Arial", 9), fg=color_texto, bg=bg_crema,
                 cursor="hand2").pack(pady=2)
        tk.Label(main_frame, text="CREAR UNA CUENTA / REGÍSTRATE AQUÍ", font=("Arial", 9, "underline"), fg=color_texto,
                 bg=bg_crema, cursor="hand2").pack(pady=2)

        # --- FOOTER ---
        tk.Label(self, text="© 2025 Jenny & Jack. Todos los derechos reservados.", font=("Arial", 8), fg="#888888",
                 bg=bg_crema).pack(side="bottom", pady=10)

    def validar_login(self):
        usuario_ingresado = self.entry_usuario.get().strip()
        contrasena_ingresada = self.entry_pass.get().strip()

        try:
            conexion = mysql.connector.connect(host='localhost', user='root', password='12345678', database='TECPET')

            if conexion.is_connected():
                cursor = conexion.cursor(dictionary=True)
                query = "SELECT * FROM users WHERE username = %s AND password_hash = %s AND is_active = 1"
                cursor.execute(query, (usuario_ingresado, contrasena_ingresada))
                usuario_db = cursor.fetchone()

                if usuario_db:
                    self.destroy()
                    MenuPrincipal().mainloop()
                else:
                    messagebox.showerror("Error", "Usuario o contraseña incorrectos.")

        except Error as e:
            messagebox.showerror("Error de Conexión", f"No se pudo conectar a MySQL.\nDetalle: {e}")

        finally:
            if 'conexion' in locals() and conexion.is_connected():
                cursor.close()
                conexion.close()


if __name__ == "__main__":
    app_login = Login()
    app_login.mainloop()