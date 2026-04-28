#instalación de liberias
import streamlit as st
import pandas as pd
import numpy as np

# Función elegida: Depreciación acumulada para el Ejercicio 3
def depreciacion_lineal_periodo(costo_activo, valor_residual, vida_util_anios, anio_consultado):
    """
    Calcula la depreciación acumulada hasta un año específico usando el método de línea recta.
    """

    if vida_util_anios <= 0:
        return "Error: la vida útil debe ser mayor que cero."

    if anio_consultado < 1 or anio_consultado > vida_util_anios:
        return "Error: año consultado fuera del rango de vida útil."

    depreciacion_anual = (costo_activo - valor_residual) / vida_util_anios

    return depreciacion_anual * anio_consultado

# Validaciones para el Ejercicio 4
def validar_positivo(valor, nombre, permitir_cero=False):
    """Valida que un valor sea positivo."""
    
    if permitir_cero:
        if valor < 0:
            raise ValueError(f"{nombre} no puede ser negativo.")
    else:
        if valor <= 0:
            raise ValueError(f"{nombre} debe ser mayor que cero.")

def validar_porcentaje(valor, nombre):
    """Valida que un porcentaje esté entre 0 y 100."""
    
    if valor < 0 or valor > 100:
        raise ValueError(f"{nombre} debe estar entre 0 y 100.")

# Clase para el Ejercicio 4 (proyecto de inversión)
class ProyectoInversion:

    def __init__(self, nombre_proyecto, inversion_inicial, flujos, tasa_descuento_pct):

        self.nombre_proyecto = nombre_proyecto
        self.inversion_inicial = inversion_inicial
        self.flujos = flujos
        self.tasa_descuento_pct = tasa_descuento_pct

        validar_positivo(self.inversion_inicial, "Inversión inicial")
        validar_porcentaje(self.tasa_descuento_pct, "Tasa descuento")

        if not isinstance(self.flujos, list) or len(self.flujos) == 0:
            raise ValueError("Debe ingresar una lista de flujos.")

        for flujo in self.flujos:
            validar_positivo(flujo, "Flujo", permitir_cero=True)

    def calcular_vpn(self):

        tasa = self.tasa_descuento_pct / 100
        vpn = -self.inversion_inicial

        for periodo, flujo in enumerate(self.flujos, start=1):
            vpn += flujo / ((1 + tasa) ** periodo)

        return vpn

    def calcular_roi(self):

        utilidad_neta = sum(self.flujos) - self.inversion_inicial
        return (utilidad_neta / self.inversion_inicial) * 100

    def calcular_payback_simple(self):

        flujo_promedio = sum(self.flujos) / len(self.flujos)
        return self.inversion_inicial / flujo_promedio

    def resumen(self):

        vpn = self.calcular_vpn()

        return {
            "Proyecto": self.nombre_proyecto,
            "Inversión": self.inversion_inicial,
            "Tasa %": self.tasa_descuento_pct,
            "Flujos": str(self.flujos),
            "VPN": round(vpn, 2),
            "ROI %": round(self.calcular_roi(), 2),
            "Payback": round(self.calcular_payback_simple(), 2),
            "Decisión": "Viable" if vpn > 0 else "No viable"
        }

# Menú lateral
menu = st.sidebar.selectbox(
    "Navegación",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

# Esquema de las hojas
if menu == "Home":
    st.title("🏠 Home")
    st.subheader("Inicio del trabajo")
    st.write("Empezamos a desarrollar el trabajo.")
    #Logo personal, logo de Python DMC o imagen representativa
    st.image("DMC Logo.png", width=100)
    
    st.markdown("""
    Apéndice:
    - 📊 Título del proyecto: Primer Trabajo DMC Python - Estudios de Python
    - 📈 Nombre completo del estudiante: Jorge Adolfo Mondragón Arboccó
    - ⚙️ Nombre del módulo: Especialización en Python for Analytics - Edición - 57
    - ⚙️ Información general del estudiante: Estudiante peruano de 44 años con muchas ganas de mantenerse actualizado
    - ⚙️ Año: 2026 (Abril)
    - ⚙️ Breve descripción del proyecto: Primer trabajo del módulo Python for Analytics 
    - ⚙️ Tecnologías utilizadas: Python, Anaconda
                    
    **Selecciona una opción en el menú izquierdo para ver el desarrollo de los ejercicios.**
    """)

elif menu == "Ejercicio 1":
    st.title("📊 Ejercicio 1")
    st.subheader("Flujo de caja con listas")
    
    # Descripción
    st.markdown("""
    El ejercicio muestra el flujo de caja ingresando tres variables (concepto, tipo y valor) en tiempo real.
    """)

    # Inicializar lista en sesión
    if "movimientos" not in st.session_state:
        st.session_state.movimientos = []

    # Widgets de entrada
    concepto = st.text_input("📌 Concepto:")
    tipo = st.selectbox("📂 Tipo de movimiento:", ["Ingreso", "Gasto"])
    valor = st.number_input("💵 Valor:", min_value=0.0, step=1.0)

    # Botón para agregar movimiento
    if st.button("➕ Agregar movimiento"):
        if concepto and valor > 0:
            st.session_state.movimientos.append({
                "Concepto": concepto,
                "Tipo": tipo,
                "Valor": valor
        })
            st.success("Movimiento agregado correctamente")
        else:
            st.error("Por favor completa todos los campos correctamente")

    # Mostrar resultados si hay datos
    if st.session_state.movimientos:
        df = pd.DataFrame(st.session_state.movimientos)
        st.subheader("📋 Movimientos registrados")
        st.dataframe(df)

        # Cálculos
        total_ingresos = df[df["Tipo"] == "Ingreso"]["Valor"].sum()
        total_gastos = df[df["Tipo"] == "Gasto"]["Valor"].sum()
        saldo = total_ingresos - total_gastos

        st.subheader("📊 Resumen financiero")

        col1, col2, col3 = st.columns(3)
        col1.metric("Ingresos", f"S/ {total_ingresos:,.2f}")
        col2.metric("Gastos", f"S/ {total_gastos:,.2f}")
        col3.metric("Saldo", f"S/ {saldo:,.2f}")

        # Estado del flujo
        if saldo > 0:
            st.success("✅ Flujo de caja positivo (a favor)")
        elif saldo < 0:
            st.error("❌ Flujo de caja negativo (en contra)")
        else:
            st.info("⚖️ Flujo de caja equilibrado")          
                        
    #> *Nota:* Selecciona una opción en el menú izquierdo para ver el desarrollo de los ejercicios.
    #""")

elif menu == "Ejercicio 2":
    st.title("📈 Ejercicio 2")
    st.subheader("Registro con NumPy, arrays y DataFrame")

    # Descripción   
    st.markdown("""
    Este ejercicio permite registrar productos utilizando arreglos de NumPy. Cada registro se almacena en arreglos y se visualiza en un DataFrame actualizado.
    """)

    # Inicializar arrays en session_state
    if "nombres" not in st.session_state:
        st.session_state.nombres = np.array([])
        st.session_state.categorias = np.array([])
        st.session_state.precios = np.array([])
        st.session_state.cantidades = np.array([])
        st.session_state.totales = np.array([])

    # Formulario de ingreso
    st.subheader("📥 Ingreso de datos:")

    nombre = st.text_input("Nombre del producto:")
    categoria = st.selectbox("Categoría:", ["Tecnología", "Alimentos", "Ropa", "Otros"])
    precio = st.number_input("Precio:", min_value=0.0, step=1.0)
    cantidad = st.number_input("Cantidad:", min_value=0, step=1)

    # Botón agregar
    if st.button("➕ Agregar registro"):
        if nombre and precio > 0 and cantidad > 0:
            total = precio * cantidad

            # Agregar a arrays (NumPy)
            st.session_state.nombres = np.append(st.session_state.nombres, nombre)
            st.session_state.categorias = np.append(st.session_state.categorias, categoria)
            st.session_state.precios = np.append(st.session_state.precios, precio)
            st.session_state.cantidades = np.append(st.session_state.cantidades, cantidad)
            st.session_state.totales = np.append(st.session_state.totales, total)

            st.success("Registro agregado correctamente.")
        else:
            st.error("Completa correctamente todos los campos.")

    # Mostrar DataFrame
    if len(st.session_state.nombres) > 0:
        df = pd.DataFrame({
            "Producto": st.session_state.nombres,
            "Categoría": st.session_state.categorias,
            "Precio": st.session_state.precios,
            "Cantidad": st.session_state.cantidades,
            "Total": st.session_state.totales
        })

        st.subheader("📊 Registros almacenados")
        st.dataframe(df)

elif menu == "Ejercicio 3":
    st.title("📈 Ejercicio 3")
    st.subheader("Uso de funciones desde una librería externa: Depreciación acumulada")
    
    st.markdown("""
    La función elegida fue la de **Depreciación Acumulada** la cual calcula la depreciación acumulada hasta un año específico usando línea recta.
    """)

    # Inicializar histórico
    if "historial" not in st.session_state:
        st.session_state.historial = []

    # Selección de función
    funcion = st.selectbox(
        "Seleccione una función:",
        ["Depreciación acumulada"]
    )

    # Formulario
    if funcion == "Depreciación acumulada":

        st.subheader("📌 Ingrese parámetros")

        costo = st.number_input("Costo del activo:", min_value=0.0, step=100.0)
        residual = st.number_input("Valor residual:", min_value=0.0, step=100.0)
        vida = st.number_input("Vida útil (en años):", min_value=1, step=1)
        anio = st.number_input("Año consultado:", min_value=1, step=1)

        # Botón ejecutar
        if st.button("▶ Ejecutar función"):

            resultado = depreciacion_lineal_periodo(
                costo,
                residual,
                vida,
                anio
            )

            # Mostrar resultado
            st.subheader("✅ Resultado")

            if isinstance(resultado, str):
                st.error(resultado)

            else:
                st.success(f"Depreciación acumulada: S/ {resultado:,.2f}")

                # Guardar histórico en un dataframe
                st.session_state.historial.append({
                    "Función": funcion,
                    "Costo Activo": costo,
                    "Valor Residual": residual,
                    "Vida Útil": vida,
                    "Año Consultado": anio,
                    "Resultado": resultado
                })

    # Histórico en dataframe
    if len(st.session_state.historial) > 0:

        st.subheader("📋 Histórico de resultados")
        df_historial = pd.DataFrame(st.session_state.historial)
        st.dataframe(df_historial, use_container_width=True)

elif menu == "Ejercicio 4":
    st.title("📈 Ejercicio 4")
    st.subheader("Uso de clases desde una librería externa con CRUD")
    
    st.markdown("""
    Aplicación para administrar proyectos de inversión usando Programación Orientada a Objetos.
    Incluye operaciones CRUD: Crear, Leer, Actualizar, Eliminar
    """)

    # Base temporal
    if "proyectos" not in st.session_state:
        st.session_state.proyectos = []

    # TABS
    tab1, tab2, tab3, tab4 = st.tabs(
        ["➕ Crear", "📋 Leer", "✏️ Actualizar", "🗑️ Eliminar"]
    )

    # Crear
    with tab1:

        st.subheader("Registrar nuevo proyecto")

        nombre = st.text_input("Nombre del proyecto:")
        inversion = st.number_input("Inversión inicial:", min_value=0.0, step=1000.0)
        tasa = st.number_input("Tasa descuento (%):", min_value=0.0, max_value=100.0)

        flujo1 = st.number_input("Flujo Año 1:", step=100.0)
        flujo2 = st.number_input("Flujo Año 2:", step=100.0)
        flujo3 = st.number_input("Flujo Año 3:", step=100.0)

        if st.button("Guardar Proyecto"):

            try:
                nuevo = ProyectoInversion(
                    nombre,
                    inversion,
                    [flujo1, flujo2, flujo3],
                    tasa
                )

                st.session_state.proyectos.append(nuevo)

                st.success("Proyecto registrado correctamente")

            except Exception as e:
                st.error(str(e))

    # Leer
    with tab2:

        st.subheader("Listado de proyectos")

        if len(st.session_state.proyectos) > 0:

            data = [p.resumen() for p in st.session_state.proyectos]
            df = pd.DataFrame(data)

            st.dataframe(df, use_container_width=True)

        else:
            st.info("No existen registros.")

    # Actualizar
    with tab3:

        st.subheader("Actualizar proyecto")

        if len(st.session_state.proyectos) > 0:

            nombres = [p.nombre_proyecto for p in st.session_state.proyectos]

            seleccionado = st.selectbox("Seleccione proyecto", nombres)

            indice = nombres.index(seleccionado)
            actual = st.session_state.proyectos[indice]

            nuevo_nombre = st.text_input(
                "Nuevo nombre",
                value=actual.nombre_proyecto
            )

            nueva_inversion = st.number_input(
                "Nueva inversión",
                value=float(actual.inversion_inicial)
            )

            nueva_tasa = st.number_input(
                "Nueva tasa (%)",
                value=float(actual.tasa_descuento_pct)
            )

            if st.button("Actualizar Registro"):

                try:
                    actualizado = ProyectoInversion(
                        nuevo_nombre,
                        nueva_inversion,
                        actual.flujos,
                        nueva_tasa
                    )

                    st.session_state.proyectos[indice] = actualizado

                    st.success("Proyecto actualizado correctamente")

                except Exception as e:
                    st.error(str(e))

        else:
            st.info("No existen proyectos para actualizar.")

    # Eliminar
    with tab4:

        st.subheader("Eliminar proyecto")

        if len(st.session_state.proyectos) > 0:

            nombres = [p.nombre_proyecto for p in st.session_state.proyectos]

            eliminar = st.selectbox("Seleccione proyecto a eliminar", nombres)

            if st.button("Eliminar Registro"):

                indice = nombres.index(eliminar)
                st.session_state.proyectos.pop(indice)

                st.success("Proyecto eliminado correctamente")

        else:
            st.info("No existen proyectos para eliminar.")