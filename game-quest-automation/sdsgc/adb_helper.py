"""
Módulo ADB helper para Seven Deadly Sins: Grand Cross
Proporciona funciones básicas para interactuar con el dispositivo Android via ADB.
"""

import subprocess
import time
import json
import os
import sys


def load_config(config_path: str = None) -> dict:
    """Carga la configuración desde config.json."""
    if config_path is None:
        config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_adb(cmd: list, config: dict, capture: bool = False) -> str:
    """Ejecuta un comando ADB."""
    adb = config["device"]["adb_path"]
    device_id = config["device"].get("device_id")

    full_cmd = [adb]
    if device_id:
        full_cmd += ["-s", device_id]
    full_cmd += cmd

    if capture:
        result = subprocess.run(full_cmd, capture_output=True, text=True)
        return result.stdout.strip()
    else:
        subprocess.run(full_cmd, check=True)
        return ""


def check_device(config: dict) -> bool:
    """Verifica que haya un dispositivo conectado y accesible."""
    output = run_adb(["devices"], config, capture=True)
    lines = [l for l in output.splitlines() if "\t" in l]
    connected = [l for l in lines if "device" in l and "offline" not in l]
    if not connected:
        print("[ERROR] No se encontró ningún dispositivo Android conectado.")
        print("        Pasos para conectar:")
        print("        1. Activa 'Depuración USB' en Ajustes > Opciones de desarrollador")
        print("        2. Conecta el cable USB y acepta la autorización en el dispositivo")
        print("        3. Ejecuta 'adb devices' para verificar la conexión")
        return False
    print(f"[OK] Dispositivo conectado: {connected[0].split(chr(9))[0]}")
    return True


def tap(x: int, y: int, config: dict, label: str = "") -> None:
    """Envía un tap en las coordenadas dadas."""
    if label:
        print(f"  -> Tap: {label} ({x}, {y})")
    run_adb(["shell", "input", "tap", str(x), str(y)], config)
    time.sleep(config["delays"]["tap"])


def tap_coords(coords: list, config: dict, label: str = "") -> None:
    """Tap usando una lista de coordenadas [x, y]."""
    tap(coords[0], coords[1], config, label)


def swipe(x1: int, y1: int, x2: int, y2: int, duration_ms: int, config: dict, label: str = "") -> None:
    """Envía un swipe entre dos puntos."""
    if label:
        print(f"  -> Swipe: {label}")
    run_adb(["shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration_ms)], config)
    time.sleep(config["delays"]["short"])


def press_back(config: dict) -> None:
    """Presiona el botón de regreso de Android."""
    run_adb(["shell", "input", "keyevent", "4"], config)
    time.sleep(config["delays"]["short"])


def press_home(config: dict) -> None:
    """Presiona el botón Home de Android."""
    run_adb(["shell", "input", "keyevent", "3"], config)
    time.sleep(config["delays"]["short"])


def screenshot(output_path: str, config: dict) -> str:
    """Toma un screenshot y lo descarga al PC."""
    remote = "/sdcard/sdsgc_screen.png"
    run_adb(["shell", "screencap", "-p", remote], config)
    run_adb(["pull", remote, output_path], config)
    run_adb(["shell", "rm", remote], config)
    print(f"  -> Screenshot guardado en: {output_path}")
    return output_path


def wait(seconds: float, reason: str = "") -> None:
    """Espera un número de segundos con mensaje opcional."""
    msg = f"  -> Esperando {seconds}s"
    if reason:
        msg += f" ({reason})"
    print(msg)
    time.sleep(seconds)


def open_game(config: dict) -> bool:
    """Abre el juego Seven Deadly Sins: Grand Cross."""
    package = "com.netmarble.nanatsu.global"
    print("[*] Abriendo Seven Deadly Sins: Grand Cross...")
    run_adb(["shell", "monkey", "-p", package, "-c", "android.intent.category.LAUNCHER", "1"], config)
    wait(config["delays"]["long"], "cargando el juego")
    wait(config["delays"]["long"], "pantalla de título")
    return True


def get_screen_size(config: dict) -> tuple:
    """Obtiene la resolución real del dispositivo conectado."""
    output = run_adb(["shell", "wm", "size"], config, capture=True)
    # Output: "Physical size: 1080x2340"
    if "Physical size:" in output:
        size = output.split("Physical size:")[-1].strip()
        w, h = size.split("x")
        return int(w), int(h)
    return None, None
