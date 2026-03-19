#!/usr/bin/env python3
"""
Automatización de misiones diarias - Seven Deadly Sins: Grand Cross
============================================================
Uso:
    python daily_automation.py                  # Ejecuta todas las misiones configuradas
    python daily_automation.py --screenshot     # Toma screenshot para calibrar coordenadas
    python daily_automation.py --check          # Verifica conexión ADB
    python daily_automation.py --missions boss pvp  # Ejecuta solo misiones específicas
    python daily_automation.py --config mi_config.json  # Usa un archivo de config personalizado
"""

import argparse
import sys
import os
import time

# Agregar el directorio actual al path para importar módulos locales
sys.path.insert(0, os.path.dirname(__file__))

from adb_helper import load_config, check_device, open_game, screenshot, get_screen_size
from missions import (
    claim_login_bonus,
    claim_mail,
    run_boss_battle,
    run_pvp,
    run_tavern_side_story,
    claim_daily_missions,
)


BANNER = """
╔══════════════════════════════════════════════════════════╗
║   Seven Deadly Sins: Grand Cross - Daily Automation      ║
║   Automatización de Misiones Diarias via ADB             ║
╚══════════════════════════════════════════════════════════╝
"""

MISSIONS_MAP = {
    "login":    ("Login Bonus",           "login_bonus",          claim_login_bonus),
    "mail":     ("Correo / Buzón",        "claim_mail",           claim_mail),
    "boss":     ("Boss Battle",           "boss_battle",          None),  # usa runs
    "pvp":      ("PVP",                   "pvp",                  None),  # usa runs
    "tavern":   ("Tavern Side Story",     "tavern_side_story",    None),  # usa runs
    "daily":    ("Daily Missions Claim",  "daily_missions_claim", claim_daily_missions),
}


def run_all_missions(config: dict, selected: list = None) -> None:
    """Ejecuta todas (o las seleccionadas) misiones diarias según la configuración."""
    missions_cfg = config["missions"]
    results = {}

    def _run(key: str, label: str, fn, *args):
        print(f"\n{'='*60}")
        try:
            fn(config, *args)
            results[label] = "OK"
        except Exception as e:
            print(f"[ERROR] {label}: {e}")
            results[label] = f"FALLO: {e}"

    # Login bonus
    if _should_run("login", selected, missions_cfg.get("login_bonus", True)):
        _run("login", "Login Bonus", claim_login_bonus)

    # Correo
    if _should_run("mail", selected, missions_cfg.get("claim_mail", True)):
        _run("mail", "Correo", claim_mail)

    # Boss battle
    boss_cfg = missions_cfg.get("boss_battle", {})
    if _should_run("boss", selected, boss_cfg.get("enabled", True)):
        runs = boss_cfg.get("runs", 3)
        _run("boss", "Boss Battle", run_boss_battle, runs)

    # PVP
    pvp_cfg = missions_cfg.get("pvp", {})
    if _should_run("pvp", selected, pvp_cfg.get("enabled", True)):
        runs = pvp_cfg.get("runs", 3)
        _run("pvp", "PVP", run_pvp, runs)

    # Tavern
    tavern_cfg = missions_cfg.get("tavern_side_story", {})
    if _should_run("tavern", selected, tavern_cfg.get("enabled", True)):
        runs = tavern_cfg.get("runs", 2)
        _run("tavern", "Tavern Side Story", run_tavern_side_story, runs)

    # Daily missions claim
    if _should_run("daily", selected, missions_cfg.get("daily_missions_claim", True)):
        _run("daily", "Daily Missions Claim", claim_daily_missions)

    # Resumen final
    print(f"\n{'='*60}")
    print("RESUMEN DE EJECUCIÓN:")
    for label, status in results.items():
        icon = "✓" if status == "OK" else "✗"
        print(f"  {icon} {label}: {status}")
    print(f"{'='*60}\n")


def _should_run(key: str, selected: list, enabled: bool) -> bool:
    """Determina si una misión debe ejecutarse."""
    if selected:
        return key in selected
    return enabled


def cmd_screenshot(config: dict) -> None:
    """Toma un screenshot para ayudar a calibrar coordenadas."""
    output = "sdsgc_calibrate.png"
    print(f"Tomando screenshot -> {output}")
    print("Tip: Abre la imagen y usa un editor para ver las coordenadas X,Y de cada botón.")
    screenshot(output, config)

    # Mostrar resolución real del dispositivo
    w, h = get_screen_size(config)
    if w and h:
        cfg_res = config["device"]["resolution"]
        print(f"\nResolución del dispositivo: {w}x{h}")
        print(f"Resolución en config.json: {cfg_res}")
        if f"{w}x{h}" != cfg_res:
            print(f"\n[AVISO] La resolución NO coincide con la config.")
            print(f"        Actualiza 'device.resolution' en config.json a {w}x{h}")
            print(f"        y ajusta todas las coordenadas proporcionalmente.")
            ratio_x = w / int(cfg_res.split("x")[0])
            ratio_y = h / int(cfg_res.split("x")[1])
            print(f"        Factor de escala: x={ratio_x:.3f}, y={ratio_y:.3f}")


def main():
    parser = argparse.ArgumentParser(
        description="Automatización de misiones diarias para Seven Deadly Sins: Grand Cross",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python daily_automation.py                    # Todas las misiones
  python daily_automation.py --check            # Solo verificar conexión ADB
  python daily_automation.py --screenshot       # Captura pantalla para calibrar
  python daily_automation.py --missions boss pvp  # Solo boss + pvp
  python daily_automation.py --no-open          # No abrir el juego (ya está abierto)

Misiones disponibles: login, mail, boss, pvp, tavern, daily
        """
    )
    parser.add_argument("--config", default=None, help="Ruta al archivo config.json personalizado")
    parser.add_argument("--check", action="store_true", help="Verificar conexión ADB y salir")
    parser.add_argument("--screenshot", action="store_true", help="Tomar screenshot para calibrar coordenadas")
    parser.add_argument("--missions", nargs="+", choices=["login", "mail", "boss", "pvp", "tavern", "daily"],
                        metavar="MISION", help="Ejecutar solo estas misiones específicas")
    parser.add_argument("--no-open", action="store_true", help="No abrir el juego automáticamente")

    args = parser.parse_args()

    print(BANNER)

    # Cargar configuración
    config = load_config(args.config)
    print(f"Config cargada: {args.config or 'config.json (default)'}")

    # Verificar dispositivo
    if not check_device(config):
        sys.exit(1)

    if args.check:
        w, h = get_screen_size(config)
        if w:
            print(f"Resolución del dispositivo: {w}x{h}")
        print("\n[OK] Conexión ADB verificada correctamente.")
        sys.exit(0)

    if args.screenshot:
        cmd_screenshot(config)
        sys.exit(0)

    # Abrir el juego
    if not args.no_open:
        open_game(config)

    # Ejecutar misiones
    print("\nIniciando automatización de misiones diarias...")
    run_all_missions(config, selected=args.missions)

    print("Automatización completada.")


if __name__ == "__main__":
    main()
