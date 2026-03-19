# Seven Deadly Sins: Grand Cross — Daily Automation

Automatización de misiones diarias para **Seven Deadly Sins: Grand Cross** en Android físico usando ADB y Python.

## Requisitos

| Requisito | Detalle |
|-----------|---------|
| Python | 3.8+ |
| ADB | Android Debug Bridge (incluido en Android SDK Platform-Tools) |
| Android | Depuración USB activada |

### Instalar ADB (si no lo tienes)

```bash
# Linux
sudo apt install android-tools-adb

# macOS
brew install android-platform-tools

# Windows
# Descarga Platform-Tools desde: https://developer.android.com/studio/releases/platform-tools
```

## Setup inicial

### 1. Activar Depuración USB en tu teléfono

1. Ve a **Ajustes > Acerca del teléfono**
2. Toca **Número de compilación** 7 veces
3. Ve a **Ajustes > Opciones de desarrollador**
4. Activa **Depuración por USB**
5. Conecta el cable USB al PC y acepta la autorización en el teléfono

### 2. Verificar conexión

```bash
adb devices
# Debes ver tu dispositivo listado como "device" (no "offline")
```

### 3. Calibrar coordenadas

Las coordenadas por defecto están configuradas para **1080x2340**. Si tu teléfono tiene una resolución diferente:

```bash
cd sdsgc/

# Ver resolución de tu dispositivo
python calibrate.py --info

# Capturar pantalla para medir coordenadas
python calibrate.py --screenshot
# Abre calibrate_screen.png con un editor de imagen y mide las posiciones X,Y

# Generar config escalado automáticamente (ej: para 1080x1920)
python calibrate.py --scale 1080x1920

# Probar un tap en coordenada específica
python calibrate.py --tap 540 1200

# Modo interactivo (prueba coordenadas una por una)
python calibrate.py --interactive
```

### 4. Editar config.json

Abre `sdsgc/config.json` y ajusta las coordenadas según tu pantalla. Cada sección corresponde a un elemento de la interfaz del juego.

## Uso

```bash
cd sdsgc/

# Ejecutar todas las misiones diarias
python daily_automation.py

# Solo verificar que ADB funciona
python daily_automation.py --check

# Ejecutar misiones específicas
python daily_automation.py --missions boss pvp
python daily_automation.py --missions login mail daily

# Si el juego ya está abierto
python daily_automation.py --no-open

# Usar config personalizado (para diferente resolución)
python daily_automation.py --config config_1080_1920.json
```

### Misiones disponibles

| ID | Descripción |
|----|-------------|
| `login` | Login bonus diario |
| `mail` | Reclamar recompensas del buzón |
| `boss` | Combates de jefe (Death Match) |
| `pvp` | Combates PVP |
| `tavern` | Historias de taberna (Side Stories) |
| `daily` | Reclamar recompensas del panel de misiones diarias |

## Estructura de archivos

```
sdsgc/
├── config.json           # Configuración: coordenadas, delays, misiones
├── daily_automation.py   # Script principal
├── missions.py           # Lógica de cada misión
├── adb_helper.py         # Funciones ADB (tap, swipe, screenshot...)
└── calibrate.py          # Herramienta de calibración de coordenadas
```

## Consejos

- **Calibra las coordenadas** con `calibrate.py --interactive` antes de ejecutar la automatización completa.
- Ajusta los **delays** en `config.json` si el juego va lento o se pierden pasos (aumenta los valores).
- Ejecuta el script con el juego **cerrado** para que abra automáticamente, o con `--no-open` si ya está en la pantalla principal.
- Si una misión falla, puedes ejecutarla individualmente con `--missions <id>` para diagnosticar.

## Resolución de problemas

| Problema | Solución |
|----------|----------|
| `adb: command not found` | Instala Android Platform-Tools y agrega al PATH |
| `device offline` | Desconecta y reconecta el USB, acepta la autorización |
| Tap en lugar equivocado | Usa `calibrate.py --screenshot` y ajusta coordenadas |
| Script muy rápido/lento | Ajusta los valores de `delays` en config.json |
| El juego no abre | Verifica el package name con `adb shell pm list packages \| grep nanatsu` |
