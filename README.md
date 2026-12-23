# 🚪 El dilema de Monty Hall

Aplicación educativa para experimentar con el dilema de Monty Hall y comparar las estrategias de mantener y cambiar de puerta mediante partidas manuales y simulaciones.

## Archivos

- `app.py`: punto de entrada de Streamlit.
- `juego.html`: interfaz, animaciones, lógica del juego y simulador (HTML, CSS y JavaScript, sin dependencias externas).
- `requirements.txt`: dependencia de Python.

## Publicación en GitHub y Streamlit Community Cloud

1. Crea un repositorio nuevo en [GitHub](https://github.com/new), por ejemplo `monty-hall`.
2. Descomprime el ZIP y sube los cuatro archivos directamente a la raíz del repositorio (no metas los archivos en otra carpeta). Si el repositorio está vacío, usa el enlace para subir archivos. Si ya contiene archivos, pulsa **Add file → Upload files**.
3. Pulsa **Commit changes** para guardar los archivos.
4. Entra en [Streamlit Community Cloud](https://share.streamlit.io/) y accede con tu cuenta de GitHub.
5. Crea una aplicación nueva a partir del repositorio. Selecciona tu repositorio, la rama (normalmente `main`) y como archivo principal indica `app.py`.
6. Pulsa **Deploy**. Cuando termine, podrás compartir la URL de tu aplicación.

## Ejecución local (opcional)

Con Python 3.11 o 3.12 instalado, abre una terminal en la carpeta:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

También puedes abrir `juego.html` directamente en un navegador para probar la interfaz sin instalar Python.

## Cómo funciona

- El coche se coloca aleatoriamente detrás de una de tres puertas.
- El jugador selecciona una puerta. Monty conoce la posición del coche, siempre abre otra puerta con cabra y, si puede elegir entre dos, lo hace al azar.
- El jugador mantiene o cambia su elección y se registra una única victoria o derrota.
- El simulador comparte las puertas, el modelo y las estadísticas del juego manual. En modo lento o rápido se representa cada partida. En modo masivo se animan hasta 12 partidas representativas y se contabilizan todas las partidas independientes, hasta un millón por ejecución.
- Detener conserva los resultados ya contabilizados. Reiniciar estadísticas pone los contadores a cero.

La lógica y las estadísticas se ejecutan en el navegador para que las animaciones sean fluidas, sin generar una petición a Streamlit en cada fase. Los resultados se conservan durante la sesión de la página, pero se reinician al recargarla. No se almacenan datos personales.

Las probabilidades teóricas son 1/3 (mantener) y 2/3 (cambiar). Están disponibles en un apartado desplegable para que el alumnado pueda experimentar antes de descubrir la respuesta.
