# 🤖 Bot Delivery Simulator - Optimización de Rutas y Cálculo Diferencial

Este proyecto consiste en una aplicación web interactiva desarrollada en **Python** utilizando **Streamlit**. La app simula un sistema de navegación para un robot de reparto en una cuadrícula con obstáculos, evaluando diferentes rutas y aplicando conceptos de **Cálculo Diferencial** para modelar la congestión vehicular en base a la hora del día.

## 📊 Componente Matemático: Modelo de Congestión

El núcleo del análisis matemático se centra en evaluar cómo varía el tiempo de retraso en función de las horas pico. 

1. **Función de Velocidad $v(t)$:** Modela la velocidad del bot (afectada por la dificultad del mapa y factores estocásticos) usando campanas de Gauss para representar los flujos de tráfico pesado a las 13:30 y 18:00 horas.
2. **Función de Tiempo $T(t)$:** Define el tiempo de demora, calculado de forma inversamente proporcional a la velocidad:
   $$T(t) = \frac{\text{Distancia}}{v(t)}$$
3. **Derivada $T'(t)$ (Tasa de Cambio):** Representa la aceleración o desaceleración del tiempo de retraso. Físicamente, cuando $T'(t) = 0$, nos encontramos en un punto crítico (máximo de congestión), permitiendo entender los peores escenarios para el reparto.

---

## 🛠️ Características de la Aplicación

* **Algoritmo de Búsqueda:** Implementación de una variante de Búsqueda en Anchura (BFS) para encontrar hasta 3 rutas alternativas evadiendo obstáculos.
* **Interfaz Gráfica:** Renderizado dinámico del mapa en formato ASCII animado a través de la interfaz de Streamlit.
* **Visualización de Datos:** Gráficos interactivos generados con `matplotlib` y `numpy` que muestran en paralelo la función de costo temporal $T(t)$ y su derivada $T'(t)$.

---

## 🚀 Instalación y Ejecución

Para correr este proyecto localmente, sigue estos pasos:

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/carloss2003/calculo-diferencial-proyecto.git](https://github.com/carloss2003/calculo-diferencial-proyecto.git)
   cd calculo-diferencial-proyecto
