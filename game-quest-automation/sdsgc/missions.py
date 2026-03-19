"""
Módulo de misiones para Seven Deadly Sins: Grand Cross
Contiene funciones para automatizar cada tipo de misión diaria.
"""

import time
from adb_helper import tap_coords, tap, wait, press_back


# ---------------------------------------------------------------------------
# LOGIN BONUS
# ---------------------------------------------------------------------------

def claim_login_bonus(config: dict) -> bool:
    """
    Reclama el bono de inicio de sesión diario.
    Asume que el pop-up de login bonus aparece automáticamente al abrir el juego.
    """
    print("\n[LOGIN BONUS] Reclamando bono diario...")
    coords = config["coordinates"]

    # Si el pop-up de login bonus está visible, hacer tap en claim
    tap_coords(coords["login_bonus"]["claim"], config, "Claim login bonus")
    wait(config["delays"]["animation"], "animación de recompensa")
    tap_coords(coords["navigation"]["ok_button"], config, "OK")
    wait(config["delays"]["short"])

    print("[LOGIN BONUS] Completado.")
    return True


# ---------------------------------------------------------------------------
# CORREO / MAILBOX
# ---------------------------------------------------------------------------

def claim_mail(config: dict) -> bool:
    """
    Abre el buzón y reclama todas las recompensas pendientes.
    """
    print("\n[CORREO] Reclamando recompensas del buzón...")
    coords = config["coordinates"]

    tap_coords(coords["mailbox"]["icon"], config, "Abrir buzón")
    wait(config["delays"]["loading_screen"], "cargando buzón")

    tap_coords(coords["mailbox"]["claim_all"], config, "Reclamar todo")
    wait(config["delays"]["animation"], "animación de recompensas")

    tap_coords(coords["mailbox"]["ok"], config, "OK")
    wait(config["delays"]["short"])

    press_back(config)
    wait(config["delays"]["short"])

    print("[CORREO] Completado.")
    return True


# ---------------------------------------------------------------------------
# BOSS BATTLE / DEATH MATCH
# ---------------------------------------------------------------------------

def run_boss_battle(config: dict, runs: int = 3) -> bool:
    """
    Ejecuta combates de jefe (Death Match) el número de veces indicado.
    Usa batalla automática para que el juego resuelva el combate solo.
    """
    print(f"\n[BOSS BATTLE] Iniciando {runs} combates de jefe...")
    coords = config["coordinates"]

    tap_coords(coords["boss_battle"]["menu"], config, "Menú Boss Battle")
    wait(config["delays"]["loading_screen"])

    tap_coords(coords["boss_battle"]["death_match"], config, "Death Match")
    wait(config["delays"]["animation"])

    for i in range(1, runs + 1):
        print(f"  [Run {i}/{runs}]")

        tap_coords(coords["boss_battle"]["start"], config, "Iniciar combate")
        wait(config["delays"]["loading_screen"], "cargando batalla")

        # Activar batalla automática y velocidad x2
        tap_coords(coords["boss_battle"]["auto_battle"], config, "Auto battle ON")
        tap_coords(coords["boss_battle"]["speed_up"], config, "Velocidad x2")

        wait(config["delays"]["after_battle"] * 5, "esperando fin de batalla")

        tap_coords(coords["boss_battle"]["next"], config, "Siguiente")
        wait(config["delays"]["animation"])

    press_back(config)
    wait(config["delays"]["short"])

    print("[BOSS BATTLE] Completado.")
    return True


# ---------------------------------------------------------------------------
# PVP
# ---------------------------------------------------------------------------

def run_pvp(config: dict, runs: int = 3) -> bool:
    """
    Ejecuta combates PVP el número de veces indicado.
    Útil para completar misiones diarias de PVP.
    """
    print(f"\n[PVP] Iniciando {runs} combates PvP...")
    coords = config["coordinates"]

    tap_coords(coords["pvp"]["menu"], config, "Menú PVP")
    wait(config["delays"]["loading_screen"])

    tap_coords(coords["pvp"]["quick_match"], config, "Quick Match")
    wait(config["delays"]["animation"])

    for i in range(1, runs + 1):
        print(f"  [Run {i}/{runs}]")

        tap_coords(coords["pvp"]["start"], config, "Iniciar PVP")
        wait(config["delays"]["loading_screen"], "buscando oponente")
        wait(config["delays"]["after_battle"] * 4, "esperando fin de batalla PVP")

        tap_coords(coords["pvp"]["next"], config, "Siguiente / OK")
        wait(config["delays"]["animation"])

    press_back(config)
    wait(config["delays"]["short"])

    print("[PVP] Completado.")
    return True


# ---------------------------------------------------------------------------
# TAVERN / SIDE STORY
# ---------------------------------------------------------------------------

def run_tavern_side_story(config: dict, runs: int = 2) -> bool:
    """
    Ejecuta historias de taberna (side stories) el número de veces indicado.
    """
    print(f"\n[TAVERN] Ejecutando {runs} historias de taberna...")
    coords = config["coordinates"]

    tap_coords(coords["tavern"]["icon"], config, "Abrir Taberna")
    wait(config["delays"]["loading_screen"])

    tap_coords(coords["tavern"]["side_story_tab"], config, "Tab Side Story")
    wait(config["delays"]["animation"])

    tap_coords(coords["tavern"]["first_story"], config, "Primera historia")
    wait(config["delays"]["animation"])

    for i in range(1, runs + 1):
        print(f"  [Run {i}/{runs}]")

        tap_coords(coords["tavern"]["start"], config, "Iniciar historia")
        wait(config["delays"]["loading_screen"])

        # Saltar diálogos / animaciones
        for _ in range(8):
            tap_coords(coords["tavern"]["skip"], config, "Skip")
            wait(0.3)

        wait(config["delays"]["after_battle"] * 3, "esperando resultado")

        tap_coords(coords["tavern"]["next"], config, "Siguiente")
        wait(config["delays"]["animation"])

    press_back(config)
    press_back(config)
    wait(config["delays"]["short"])

    print("[TAVERN] Completado.")
    return True


# ---------------------------------------------------------------------------
# DAILY MISSIONS (reclamar recompensas del panel de misiones diarias)
# ---------------------------------------------------------------------------

def claim_daily_missions(config: dict) -> bool:
    """
    Abre el panel de misiones diarias y reclama todas las recompensas disponibles.
    """
    print("\n[DAILY MISSIONS] Reclamando recompensas de misiones diarias...")
    coords = config["coordinates"]

    tap_coords(coords["daily_missions"]["tab"], config, "Panel de misiones")
    wait(config["delays"]["loading_screen"])

    # Intentar reclamar las primeras misiones completadas
    for i, key in enumerate(["first_mission", "second_mission", "third_mission"], 1):
        print(f"  -> Misión {i}")
        tap_coords(coords["daily_missions"][key], config, f"Misión {i}")
        wait(config["delays"]["animation"])
        tap_coords(coords["daily_missions"]["claim_reward"], config, "Reclamar")
        wait(config["delays"]["animation"])
        tap_coords(coords["navigation"]["ok_button"], config, "OK")
        wait(config["delays"]["short"])

    press_back(config)
    wait(config["delays"]["short"])

    print("[DAILY MISSIONS] Completado.")
    return True
