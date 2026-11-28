# YT to MP4

Script en Python que descarga un video de YouTube y lo guarda directamente
en MP4, usando [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) y `ffmpeg`. No
depende de páginas de terceros ni de apps externas: todo corre en tu
computadora.

Incluye dos formas de usarlo:

- **`main.py`**: script de línea de comandos (igual de simple que pegar un
  link y esperar).
- **`interfaz.py`**: una interfaz gráfica **liviana** hecha con `tkinter`
  (viene incluido en Python, así que no suma ninguna dependencia nueva)
  para no tener que usar la terminal.

Los MP4 se guardan en la carpeta [`outputs/`](outputs).

## Inicio rápido (para quien no sabe de programación)

### Primera vez en Windows

1. **Instalá Python** (una sola vez). Entrá a
   <https://www.python.org/downloads/>, descargá la versión más nueva
   (tiene que ser **3.11 o superior**) y abrí el instalador.
   **Importante:** en la primera pantalla marcá la casilla
   **"Add python.exe to PATH"** y después tocá "Install Now".

2. **Descargá el proyecto.** En esta página de GitHub tocá el botón verde
   **`<> Code`** y después **`Download ZIP`**. Se baja un archivo `.zip`.

3. **Descomprimilo.** Clic derecho sobre el `.zip` → **"Extraer todo..."**
   → "Extraer". Se crea una carpeta con los archivos del proyecto. Entrá a
   esa carpeta.

4. **Abrí el programa:** hacé doble clic en **`Abrir Convertidor.bat`**.

   - Si Windows muestra "Windows protegió su PC", tocá **"Más
     información"** → **"Ejecutar de todas formas"** (es normal con
     archivos descargados de internet).
   - Se abre una ventana negra que dice *"Preparando el programa por
     primera vez..."*. **La primera vez tarda varios minutos** (puede ser
     5 o más, según tu internet) porque descarga todo lo necesario. No la
     cierres: parece que no pasa nada, pero está trabajando. Cuando
     termina, la ventana negra se cierra sola y aparece la ventana
     **"YT to MP4"**.

5. **Usalo:** pegá el link de YouTube, tocá **"Descargar MP4"** y esperá a
   que termine el aviso "Descarga completa". El video queda en la carpeta
   **`outputs`**, dentro de la carpeta del proyecto.

### Las próximas veces

Solo hacé doble clic en **`Abrir Convertidor.bat`**. Ya no tarda: se abre
en unos segundos (se queda un momento en "Buscando actualizaciones..." y
luego aparece la ventana). **Siempre abrilo con ese archivo**, no con
otro, porque así se mantiene actualizado solo.

### Ya lo tenía instalado y dejó de funcionar (cómo actualizar)

YouTube cambia seguido y las versiones viejas se rompen (el error típico
es *"This video is not available"*). Para arreglarlo:

1. Cerrá el programa si está abierto.
2. Descargá de nuevo el proyecto desde GitHub (**`<> Code`** →
   **`Download ZIP`**) y descomprimilo en una carpeta **nueva**.
   *(Si lo tenías con git, alcanza con `git pull`.)*
3. Si querés conservar tus videos, copiá el contenido de la carpeta
   `outputs` vieja a la nueva.
4. Abrí **`Abrir Convertidor.bat`** de la carpeta nueva y esperá: va a
   tardar como la primera vez.
5. Ya podés borrar la carpeta vieja.

> Si preferís no empezar de cero y la carpeta vieja tiene una subcarpeta
> llamada `venv`, borrala y abrí el `.bat` nuevo: se vuelve a crear con
> todo actualizado.

Mientras uses `Abrir Convertidor.bat`, **no hace falta repetir esto**:
actualiza `yt-dlp` solo en cada apertura. Solo hace falta si cambió el
proyecto en sí (por ejemplo, esta guía).

### macOS / Linux

Instalá Python 3.11+ (<https://www.python.org/downloads/>), abrí una
terminal en la carpeta del proyecto y ejecutá:

```
./abrir.sh
```

Igual que en Windows: la primera vez tarda más; después se abre rápido.
(En Linux puede hacer falta `sudo apt install python3-tk`.)

### Si algo sale mal

- **"No se encontró Python"** → no marcaste "Add python.exe to PATH".
  Desinstalá Python, volvé a instalarlo marcando esa casilla y reintentá.
- **Dice que se necesita Python 3.11 o superior** → instalá una versión
  más nueva desde python.org.
- **Dice "No se pudieron instalar/actualizar las dependencias"** →
  revisá tu conexión a internet y abrilo de nuevo.
- **El video no baja pero otros sí** → ese video puede ser privado,
  borrado o bloqueado en tu país. Probá abrirlo en el navegador.
- Más casos en [Solución de problemas](#solución-de-problemas).

Todo lo que sigue (Requisitos, Instalación, Uso) es la **forma manual**
para quien prefiere usar la terminal; si seguiste esta sección no lo
necesitás.

## Requisitos (forma manual)

1. **Python 3.11 o superior.** (Las versiones nuevas de `yt-dlp` ya no
   funcionan con Python más viejo, y `pip` en silencio instala una versión
   vieja que YouTube rechaza.) Revisa tu versión con:

   ```
   python3 --version
   ```

   Si no tenés Python, descargalo de <https://www.python.org/downloads/>

   > **Windows:** el comando se llama `python`, no `python3` (si escribís
   > `python3` Windows abre la Microsoft Store en vez de ejecutar Python).
   > Usá `python --version` y, más adelante, `python main.py` en todos los
   > pasos de esta guía.

2. **ffmpeg** (necesario para unir el video y el audio en un solo MP4).

   > **Opcional:** `requirements.txt` ya instala una copia de ffmpeg
   > (`imageio-ffmpeg`) que el programa usa automáticamente si no tenés
   > ffmpeg en el sistema. Podés saltear este paso; instalarlo a mano solo
   > hace falta si querés usar el `ffmpeg` de tu sistema.

   - **Windows:** la forma más simple es con `winget` (ya viene instalado en
     Windows 10/11) desde PowerShell:

     ```
     winget install ffmpeg
     ```

     También podés descargarlo manualmente de
     <https://www.gyan.dev/ffmpeg/builds/> (build "essentials"),
     descomprimirlo y agregar la carpeta `bin` al PATH del sistema.

     ⚠️ **Importante:** después de instalar ffmpeg con `winget`, **cerrá la
     ventana de PowerShell y abrí una nueva** (o reiniciá la terminal) antes
     de seguir. `winget` agrega ffmpeg al PATH, pero una terminal ya abierta
     no se entera del cambio, así que si seguís usando la misma ventana el
     script va a fallar diciendo que no encuentra `ffmpeg`/`ffprobe` aunque
     ya esté instalado.

   - **macOS** (con [Homebrew](https://brew.sh)):

     ```
     brew install ffmpeg
     ```

   - **Linux** (Debian/Ubuntu):

     ```
     sudo apt update && sudo apt install ffmpeg
     ```

   Para confirmar que quedó instalado (en una terminal nueva):

   ```
   ffmpeg -version
   ```

3. **tkinter** (solo si vas a usar `interfaz.py`, no hace falta para
   `main.py`). En Windows y macOS viene incluido con Python. En Linux a
   veces hay que instalarlo aparte:

   - **Linux** (Debian/Ubuntu):

     ```
     sudo apt install python3-tk
     ```

## Instalación del proyecto

1. Descargá o cloná este proyecto y entrá a la carpeta:

   ```
   cd Isa-and-Edu-YT-to-MP4
   ```

2. (Opcional pero recomendado) Creá un entorno virtual para no mezclar
   dependencias con otros proyectos de Python:

   ```
   python3 -m venv venv
   source venv/bin/activate       # Windows: venv\Scripts\activate
   ```

3. Instalá las dependencias del proyecto:

   ```
   pip install -r requirements.txt
   ```

## Uso

### Opción 1: línea de comandos (`main.py`)

Ejecutá el script (en Windows usá `python`; en macOS/Linux, `python3`):

```
python3 main.py        # Windows: python main.py
```

Te va a pedir el link del video:

```
Pega el link de YouTube: https://www.youtube.com/watch?v=CrDcSDJYddM
```

También podés pasar el link directamente como argumento, sin que te lo pida:

```
python3 main.py "https://www.youtube.com/watch?v=CrDcSDJYddM"     # Windows: python
```

Cuando termine vas a ver:

```
Descarga completa. Revisa la carpeta 'outputs'.
```

### Opción 2: interfaz gráfica (`interfaz.py`)

Si preferís no usar la terminal, abrí la ventana con:

```
python3 interfaz.py        # Windows: python interfaz.py
```

Pegá el link de YouTube en el campo de texto, tocá **"Descargar MP4"** (o
apretá Enter) y vas a ver una barra de progreso mientras se descarga y se
une el video con `ffmpeg`. Al terminar aparece un aviso y el archivo queda
en `outputs/`.

---

Y el MP4 va a estar dentro de la carpeta `outputs/`, con el título del
video como nombre de archivo.

> Si pegás un link que además tiene datos de una lista de reproducción (por
> ejemplo `&list=...`), el script solo descarga ese video puntual, no la
> lista completa.

## ¿Cómo funciona?

Tanto `main.py` como `interfaz.py` usan `yt_dlp.YoutubeDL` para:

1. Buscar el mejor video (`bestvideo`) y el mejor audio (`bestaudio`)
   disponibles por separado.
2. Descargar ambos flujos.
3. Unirlos en un solo archivo `.mp4` usando `ffmpeg` (`merge_output_format:
   "mp4"`), y dejarlo en `outputs/`.

`interfaz.py` es una capa liviana arriba de esa misma lógica: usa
`tkinter` (parte de la librería estándar de Python, no un framework
aparte) para la ventana, corre la descarga en un hilo secundario para que
la interfaz no se congele, y engancha los `progress_hooks` de `yt-dlp`
para mostrar el avance en una barra de progreso.

## Solución de problemas

- **Windows: `Python was not found; run without arguments to install from the Microsoft Store...`**
  Estás usando `python3`. En Windows el comando es `python` (sin el 3):

  ```
  python main.py "TU_LINK"
  ```

- **`ModuleNotFoundError: No module named 'yt_dlp'`**
  No corriste `pip install -r requirements.txt`, o lo corriste en un entorno
  virtual distinto al que estás usando para ejecutar el script.

- **`ModuleNotFoundError: No module named 'tkinter'` / `'_tkinter'`**
  Solo pasa al abrir `interfaz.py`. En Linux, instalá el paquete del
  sistema (por ejemplo `sudo apt install python3-tk` en Debian/Ubuntu) y
  volvé a intentar. En Windows y macOS, tkinter ya viene con Python; si
  falla, probá reinstalar Python marcando la opción "tcl/tk" durante la
  instalación.

- **`ERROR: Postprocessing: ffprobe and ffmpeg not found. Please install or provide the path using --ffmpeg-location`**
  ffmpeg no está instalado, o lo instalaste recién y la terminal donde estás
  corriendo el script todavía no "ve" el PATH actualizado. Esto pasa mucho
  en Windows después de `winget install ffmpeg`: **cerrá esa ventana de
  PowerShell y abrí una nueva** (no hace falta reiniciar Windows), entrá de
  nuevo a la carpeta del proyecto con `cd Isa-and-Edu-YT-to-MP4` y corré el
  script otra vez. Confirmá con `ffmpeg -version` en la ventana nueva antes
  de reintentar.

- **`ERROR: [youtube] ...: This video is not available`**
  Casi siempre es `yt-dlp` desactualizado, o una instalación vieja sin el
  runtime de JavaScript que YouTube exige hoy. Solución: abrí con
  `Abrir Convertidor.bat` (actualiza solo) o corré
  `pip install -U -r requirements.txt` dentro del entorno del proyecto.
  Si persiste con *todos* los videos, revisá que tu Python sea 3.11+. Si
  falla solo con un video concreto, probá abrirlo en el navegador: puede
  ser privado, borrado o bloqueado en tu país.

- **`HTTP Error 403: Forbidden` o "Sign in to confirm you're not a bot"**
  YouTube cambia seguido sus protecciones anti-bot y a veces bloquea
  versiones viejas de `yt-dlp`. Actualizalo así:

  ```
  pip install -U yt-dlp
  ```

  Si el error persiste (pasa sobre todo si corrés el script desde un
  servidor/VPS/entorno en la nube en vez de tu PC), puede que necesites
  pasarle cookies de tu navegador para que YouTube confirme que sos una
  persona real:

  ```
  python3 -m pip install -U yt-dlp
  yt-dlp --cookies-from-browser chrome -f "bestvideo[ext=mp4]+bestaudio[ext=m4a]" "TU_LINK"
  ```

  (cambiá `chrome` por `firefox`, `edge`, etc. según tu navegador). Esto no
  es necesario en la mayoría de las PCs personales.

- **El nombre del archivo tiene caracteres raros**
  Es el título original del video. Si querés nombres más simples, editá la
  línea `outtmpl` en `main.py` (y en `interfaz.py`, si querés que la
  interfaz también use ese formato).

- **El video se descargó sin audio, o el video queda separado del audio**
  Revisá que `ffmpeg` esté instalado y visible en el PATH (`ffmpeg
  -version`). Sin `ffmpeg`, `yt-dlp` no puede unir el flujo de video y el
  de audio en un solo MP4.

## Estructura del proyecto

```
Isa-and-Edu-YT-to-MP4/
├── main.py            # script principal (línea de comandos)
├── interfaz.py         # interfaz gráfica ligera (tkinter)
├── requirements.txt   # dependencias (yt-dlp, deno, ffmpeg empaquetado)
├── Abrir Convertidor.bat  # Windows: instala, actualiza y abre la interfaz
├── abrir.sh           # macOS/Linux: lo mismo
├── outputs/           # acá se guardan los MP4 descargados
├── .gitignore
└── README.md
```
