import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import random
import time
from collections import deque
from datetime import datetime

class BotDeliverySimulator:
    def __init__(self, dimension=8):
        self.dim = dimension
        self.inicio = (0, 0)
        self.meta = (dimension - 1, dimension - 1)
        self.mapa = self._generar_mapa()
        self.rutas_disponibles = []
        self.tiempos_estimados = []

    def _generar_mapa(self):
        while True:
            tablero = [["-" for _ in range(self.dim)] for _ in range(self.dim)]
            for _ in range(self.dim * 3):
                r, c = random.randint(0, self.dim-1), random.randint(0, self.dim-1)
                if (r, c) != self.inicio and (r, c) != self.meta:
                    tablero[r][c] = "#"
            if self._existe_ruta(tablero):
                tablero[self.inicio[0]][self.inicio[1]] = "S"
                tablero[self.meta[0]][self.meta[1]] = "E"
                return tablero

    def _existe_ruta(self, tablero):
        cola = deque([self.inicio])
        visitados = {self.inicio}
        while cola:
            r, c = cola.popleft()
            if (r, c) == self.meta: return True
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.dim and 0 <= nc < self.dim and tablero[nr][nc] != "#" and (nr, nc) not in visitados:
                    visitados.add((nr, nc))
                    cola.append((nr, nc))
        return False

    def calcular_tres_rutas(self):
        self.mapa = self._generar_mapa()
        self.rutas_disponibles = []
        self.tiempos_estimados = []
        for i in range(3):
            camino = self._bfs_variante()
            self.rutas_disponibles.append(camino)
            penalizacion = random.uniform(5, 20)
            self.tiempos_estimados.append(len(camino) * 2 + penalizacion)

    def _bfs_variante(self):
        cola = deque([(self.inicio, [self.inicio])])
        visitados = {self.inicio}
        while cola:
            (r, c), camino = cola.popleft()
            if (r, c) == self.meta: return camino
            vecinos = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            random.shuffle(vecinos)
            for dr, dc in vecinos:
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.dim and 0 <= nc < self.dim and self.mapa[nr][nc] != "#" and (nr, nc) not in visitados:
                    visitados.add((nr, nc))
                    cola.append(((nr, nc), camino + [(nr, nc)]))
        return []

    def generar_reporte_matematico(self, ruta_idx):
        """
        MODELO MATEMÁTICO INTACTO: Cálculo Diferencial aplicado a la congestión.
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"analisis_ruta_{ruta_idx}_{timestamp}.png"
        
        # Obtenemos métricas reales del mapa actual
        dificultad = sum(fila.count("#") for fila in self.mapa) / 10
        ruido = random.uniform(0.8, 1.2)
        
        horas = np.linspace(8, 20, 100)
        
        # 1. FUNCIÓN DE VELOCIDAD v(t) 
        vel = 50 - (20 * ruido * np.exp(-0.5 * ((horas - 13.5 - dificultad) / 1.0)**2)) - \
                   (25 * ruido * np.exp(-0.5 * ((horas - 18.0 + dificultad) / 1.5)**2))
        
        # 2. FUNCIÓN DE TIEMPO T(t) = Distancia / Velocidad
        tiempo_t = (10 / (vel/50)) * 60
        
        # 3. CÁLCULO DE LA DERIVADA T'(t)
        derivada_tiempo = np.gradient(tiempo_t, horas)
        
        plt.style.use('ggplot')
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Gráfico: Función T(t)
        ax1.plot(horas, tiempo_t, color='#c0392b', linewidth=2, label=f'Dif: {dificultad:.1f}')
        ax1.set_title('Modelo de Congestión T(t)')
        ax1.set_ylabel('Minutos de demora')
        ax1.legend()
        
        # Gráfico: Derivada T'(t)
        ax2.plot(horas, derivada_tiempo, color='#2980b9', linewidth=2)
        ax2.axhline(0, color='black', linestyle='--', linewidth=0.8)
        ax2.set_title("Derivada T'(t) - Tasa de Cambio")
        ax2.set_ylabel('Tasa de cambio')
        
        plt.tight_layout()
        plt.savefig(filename)
        return fig, filename

    def visualizar_simulacion_ui(self, ruta, placeholder):
        """Versión adaptada para animar el mapa en la interfaz web"""
        for paso in ruta:
            mapa_str = "=== BOT-DELIVERY: NAVEGACIÓN EN PROGRESO ===\n"
            mapa_str += "+" + "---+" * self.dim + "\n"
            for r in range(self.dim):
                fila_render = "|"
                for c in range(self.dim):
                    if (r, c) == paso: fila_render += " R |"
                    else: fila_render += f" {self.mapa[r][c]} |"
                mapa_str += fila_render + "\n"
            mapa_str += "+" + "---+" * self.dim + "\n"
            
            # Actualiza el contenedor en la interfaz web
            placeholder.text(mapa_str)
            time.sleep(0.2)

# --- INTERFAZ WEB CON STREAMLIT ---
def main():
    st.set_page_config(page_title="Bot Delivery App", layout="wide")
    st.title("🤖 App de Simulación: Bot Delivery")
    
    # Manejo del estado para que el mapa no se borre al hacer clics
    if "simulador" not in st.session_state:
        st.session_state.simulador = BotDeliverySimulator(dimension=8)
        st.session_state.simulador.calcular_tres_rutas()

    sim = st.session_state.simulador

    # Menú lateral para controles
    with st.sidebar:
        st.header("⚙️ Controles")
        if st.button("🗺️ Generar Nuevo Mapa"):
            sim.calcular_tres_rutas()
            st.rerun() # Recarga la app con el nuevo mapa

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Selección de Ruta")
        ruta_opciones = []
        for i in range(3):
            ruta_opciones.append(f"Ruta {chr(65+i)}: Est. {sim.tiempos_estimados[i]:.1f} min")
        
        seleccion = st.radio("Elige una ruta para el Bot:", ruta_opciones)
        idx_seleccion = ruta_opciones.index(seleccion)

        if st.button("🚀 Iniciar Recorrido"):
            mapa_placeholder = st.empty() # Contenedor para la animación ASCII
            sim.visualizar_simulacion_ui(sim.rutas_disponibles[idx_seleccion], mapa_placeholder)
            st.success("¡Destino alcanzado!")

            st.subheader("📊 Análisis Matemático de Congestión")
            fig, filename = sim.generar_reporte_matematico(idx_seleccion)
            st.pyplot(fig) # Renderiza el gráfico de Matplotlib directamente en la app web
            st.info(f"Registro matemático también guardado localmente como: {filename}")

    with col2:
        st.subheader("Mapa Inicial")
        mapa_str = "+" + "---+" * sim.dim + "\n"
        for r in range(sim.dim):
            fila_render = "|"
            for c in range(sim.dim):
                fila_render += f" {sim.mapa[r][c]} |"
            mapa_str += fila_render + "\n"
        mapa_str += "+" + "---+" * sim.dim + "\n"
        st.text(mapa_str)

if __name__ == "__main__":
    main()