# Sistema de Riego Automático con MicroPython

Proyecto de sistema de riego inteligente desarrollado en una placa **Raspberry Pi Pico** utilizando **MicroPython**, dentro del ecosistema de simulación **Wokwi**. El sistema mide la **humedad ambiental** y activa una bomba de agua si el nivel es bajo.

## Características Principales
- **Monitoreo de Humedad:** Utiliza un sensor **DHT22** para leer la humedad relativa del ambiente.
- **Control Automático:** Activa una bomba de agua (mediante un módulo de relé) si la humedad cae por debajo de un umbral predefinido.
- **Interfaz Simple:** Indicadores **LED** para el estado general del sistema y la actividad de riego.
- **Plataforma:** Implementado en una **Raspberry Pi Pico** utilizando el firmware **MicroPython**.


## Componentes Utilizados
- Raspberry Pi Pico: 1 unidad, placa principal del proyecto.
- Sensor DHT22: 1 unidad, mide temperatura y humedad relativa.
- Módulo de Relé (5V/3.3V): 1 unidad, controla la bomba de agua de forma segura.
- LED (cualquier color): 2 unidades, indicadores visuales de estado.
- Resistencia (220 Ohm): 2 unidades, para limitar la corriente de los LEDs.
- Interruptor Deslizable: 1 unidad, interruptor maestro de encendido/apagado.

## Documentación Adicional
- Se incluirán en los archivos la **arquitectura** del sistema mediante modelo de caso de uso y diagrama de actividades.
- Capturas de pantalla de la simulación del sistema.

## Consideraciones
Este proyecto fue llevado a cabo en el ecosistema de Wokwi, una herramienta de simulación para sistemas embebidos e IoT. Sin embargo, se puede llevar a la realidad, tomando en consideración que primeramente, hay que realizar un análisis de riego.

### ¿Por qué es necesario un análisis de riego?
Porque se necesita determinar la superficie total del suelo o cultivo en el que el sistema funcionará. Al determinar la superficie total, se debe de evaluar la cantidad y disposición de la bomba de agua, aspersores a utilizar y su correspondiente distribución por el perimetro. 

Y muy importante, determinar la presión del agua con que los aspersores riegan el suelo para saber, determinar el tiempo exacto en el que los aspersores, riegan de forma optima el suelo. Con esta información se podrá fijar el tiempo de riego en el programa.

Igual hay que realizar un estudio del cultivo que se estará regando, ya que con estos datos, se podrá inferir el porcentaje de humedad relativa, adecuado para regar las plantas. Dado que las necesidades de cuidado de las plantas varían en temas de humedad, temperatura y riego.