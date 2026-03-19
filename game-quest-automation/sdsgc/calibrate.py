#!/usr/bin/env python3
"""
Herramienta de calibración de coordenadas para Seven Deadly Sins: Grand Cross
=============================================================================
Permite identificar las coordenadas correctas para tu resolución de pantalla
tomando screenshots y enviando taps de prueba.

Uso:
    python calibrate.py --screenshot              # Captura la pantalla actual
    python calibrate.py --tap 540 1200            # Envía un tap de prueba en X=540, Y=1200
    python calibrate.py --scale 1080x2340         # Calcula escala desde resolución base
    python calibrate.py --interactive             # Modo interactivo
"""

import argparse
import sys
import os
import json

sys.path.insert(0, os.path.dirname(__file__))
from adb_helper import load_config, check_device, screenshot, tap, get_screen_size


def scale_coords(config: dict, target_resolution: str) -> None:
    """Escala todas las coordenadas del config.json a una nueva resolución."""
    base_res = config["device"]["resolution"]
    base_w, base_h = map(int, base_res.split("x"))
    tgt_w, tgt_h = map(int, target_resolution.split("x"))

    rx = tgt_w / base_w
    ry = tgt_h / base_h

    print(f"Resolución base: {base_w}x{base_h}")
    print(f"Resolución destino: {tgt_w}x{tgt_h}")
    print(f"Factor de escala: x={rx:.4f}, y={ry:.4f}")

    if abs(rx - 1.0) < 0.01 and abs(ry - 1.0) < 0.01:
        print("\nLas resoluciones son iguales, no se necesita escalar.")
        return

    def scale_value(obj):
        if isinstance(obj, list) and len(obj) == 2 and all(isinstance(v, (int, float)) for v in obj):
            return [round(obj[0] * rx), round(obj[1] * ry)]
        if isinstance(obj, dict):
            return {k: scale_value(v) for k, v in obj.items()}
        return obj

    scaled_coords = scale_value(config["coordinates"])
    scaled_config = dict(config)
    scaled_config["coordinates"] = scaled_coords
    scaled_config["device"]["resolution"] = target_resolution

    output_path = f"config_{target_resolution.replace('x', '_')}.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(scaled_config, f, indent=2, ensure_ascii=False)

    print(f"\nConfig escalado guardado en: {output_path}")
    print("Revisa las coordenadas manualmente con --screenshot y ajusta si es necesario.")


def interactive_mode(config: dict) -> None:
    """Modo interactivo para probar coordenadas en tiempo real."""
    print("\nMODO INTERACTIVO - Calibración de coordenadas")
    print("Comandos: 'tap X Y', 'ss' (screenshot), 'q' (salir)")
    print("-" * 50)

    while True:
        try:
            cmd = input("\nComando > ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            break

        if cmd in ("q", "quit", "salir"):
            break
        elif cmd in ("ss", "screenshot", "captura"):
            screenshot("calibrate_screen.png", config)
            print("Imagen guardada: calibrate_screen.png")
        elif cmd.startswith("tap "):
            parts = cmd.split()
            if len(parts) == 3:
                try:
                    x, y = int(parts[1]), int(parts[2])
                    print(f"Enviando tap en ({x}, {y})...")
                    tap(x, y, config, f"tap test ({x},{y})")
                except ValueError:
                    print("Uso: tap X Y  (ej: tap 540 1200)")
            else:
                print("Uso: tap X Y")
        else:
            print("Comandos: 'tap X Y', 'ss', 'q'")

    print("Saliendo del modo interactivo.")


def main():
    parser = argparse.ArgumentParser(
        description="Herramienta de calibración para SDSGC Daily Automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--config", default=None, help="Ruta al config.json")
    parser.add_argument("--screenshot", action="store_true", help="Captura la pantalla actual")
    parser.add_argument("--tap", nargs=2, type=int, metavar=("X", "Y"), help="Envía un tap en X Y")
    parser.add_argument("--scale", metavar="WxH", help="Genera config escalado para esta resolución")
    parser.add_argument("--interactive", action="store_true", help="Modo interactivo de calibración")
    parser.add_argument("--info", action="store_true", help="Muestra info del dispositivo conectado")

    args = parser.parse_args()
    config = load_config(args.config)

    if not check_device(config):
        sys.exit(1)

    if args.info:
        w, h = get_screen_size(config)
        print(f"Resolución del dispositivo: {w}x{h}")
        print(f"Resolución en config.json:  {config['device']['resolution']}")
        return

    if args.screenshot:
        screenshot("calibrate_screen.png", config)
        return

    if args.tap:
        x, y = args.tap
        tap(x, y, config, f"tap test ({x},{y})")
        return

    if args.scale:
        scale_coords(config, args.scale)
        return

    if args.interactive:
        interactive_mode(config)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
