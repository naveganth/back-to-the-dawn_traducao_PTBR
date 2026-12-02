"""One-click installer for the pt-BR patch.

AI-ASSISTED TOOLING: written with an AI coding assistant.

This module is the entry point used by the standalone release executable. It
finds the Steam installation, builds the patched file from the user's own game
data, backs up the original and installs the result. No game assets are
downloaded.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import string
import subprocess
import sys
import tempfile
from pathlib import Path

from .build import build_resources, verify_output
from .catalog import load_catalog

GAME_DIR_NAME = "Back To The Dawn_Data"
GAME_EXE = "Back To The Dawn.exe"
BACKUP_NAME = "resources.assets.vanilla-backup"


def bundled_catalog() -> Path:
    base = getattr(sys, "_MEIPASS", None)
    if base:
        return Path(base) / "data" / "pt-BR.json"
    return Path(__file__).resolve().parent.parent / "data" / "pt-BR.json"


def _steam_roots() -> list[Path]:
    roots: list[Path] = []
    if os.name == "nt":
        try:
            import winreg

            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
                value, _ = winreg.QueryValueEx(key, "SteamPath")
                roots.append(Path(value))
        except OSError:
            pass
    for letter in string.ascii_uppercase:
        for name in ("Steam", "SteamLibrary", "Games\\Steam", "Jogos\\Steam"):
            roots.append(Path(f"{letter}:\\{name}"))
    return roots


def _library_paths() -> list[Path]:
    libraries: list[Path] = []
    for root in _steam_roots():
        libraries.append(root)
        vdf = root / "steamapps" / "libraryfolders.vdf"
        try:
            text = vdf.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for match in re.findall(r'"path"\s*"([^"]+)"', text):
            libraries.append(Path(match.replace("\\\\", "\\")))
    unique: list[Path] = []
    seen: set[str] = set()
    for path in libraries:
        key = str(path).lower()
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def find_game_dirs() -> list[Path]:
    found: list[Path] = []
    seen: set[str] = set()
    for library in _library_paths():
        candidate = library / "steamapps" / "common" / "MetalHeadGames" / GAME_DIR_NAME
        key = str(candidate).lower()
        if key in seen:
            continue
        seen.add(key)
        if (candidate / "resources.assets").is_file() and (
            candidate / "globalgamemanagers"
        ).is_file():
            found.append(candidate)
    return found


def normalize_game_dir(raw: str) -> Path | None:
    text = raw.strip().strip('"').strip("'")
    if not text:
        return None
    path = Path(os.path.expandvars(os.path.expanduser(text)))
    if path.is_file():
        if path.name.lower() == GAME_EXE.lower():
            path = path.parent
        else:
            return None
    if path.name.lower() == "back to the dawn":
        candidate = path.with_name(GAME_DIR_NAME)
        if candidate.is_dir():
            path = candidate
    if path.name.lower() != GAME_DIR_NAME.lower():
        candidate = path / GAME_DIR_NAME
        if candidate.is_dir():
            path = candidate
    if (path / "resources.assets").is_file() and (path / "globalgamemanagers").is_file():
        return path
    return None


def game_running() -> bool:
    if os.name != "nt":
        return False
    try:
        result = subprocess.run(
            ["tasklist", "/FI", f"IMAGENAME eq {GAME_EXE}"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return GAME_EXE.lower() in result.stdout.lower()


def _ask(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except EOFError:
        return ""


def choose_game_dir(initial: Path | None, assume_yes: bool) -> Path | None:
    if initial:
        print(f"Jogo encontrado em:\n  {initial}\n")
        if assume_yes:
            return initial
        answer = _ask(
            "Pressione Enter para instalar nesse local, ou cole/arraste outro caminho: "
        )
        if not answer:
            return initial
        return normalize_game_dir(answer)

    print("Nao encontrei o jogo automaticamente.")
    print("Cole ou arraste a pasta 'Back To The Dawn_Data' e pressione Enter.")
    answer = _ask("Caminho: ")
    return normalize_game_dir(answer)


def install(game_dir: Path, catalog: Path, assume_yes: bool = False) -> int:
    if game_running():
        print("\nO jogo esta aberto. Feche o Back to the Dawn e tente de novo.")
        return 2

    target = game_dir / "resources.assets"
    backup = game_dir / BACKUP_NAME
    catalog_data = load_catalog(catalog)
    strings = sum(len(entries) for entries in catalog_data.values())

    print(f"\nTraducao: {strings:,} strings em {len(catalog_data)} arquivos.")
    print(f"Arquivo do jogo: {target}")
    print(f"Backup: {backup.name}")
    if not assume_yes:
        answer = _ask("\nDigite S e Enter para instalar: ").lower()
        if answer not in ("s", "sim", "y", "yes"):
            print("Cancelado.")
            return 1

    if not backup.exists():
        print("\nCriando backup do jogo original...")
        shutil.copy2(target, backup)
    else:
        print("\nBackup ja existe, mantendo o original.")

    with tempfile.TemporaryDirectory(prefix="btd-ptbr-") as temp:
        temp_dir = Path(temp)
        print("Aplicando a traducao (pode levar alguns segundos)...")
        stats = build_resources(game_dir, catalog, temp_dir)
        print(f"  {stats['patched_entries']:,} strings traduzidas.")
        print("Verificando o arquivo gerado...")
        result = verify_output(stats["output"], catalog, game_dir)
        if result["problems"]:
            print("Falha na verificacao. Nada foi instalado.")
            return 1

        print("Instalando...")
        shutil.copy2(stats["output"], target)

    print("\nPronto! Abra o jogo e escolha English para ler em portugues.")
    print("Para restaurar o original, copie o backup sobre resources.assets:")
    print(f"  {backup}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Instalador da traducao PT-BR de Back to the Dawn"
    )
    parser.add_argument("--game-dir", help="pasta Back To The Dawn_Data")
    parser.add_argument("--yes", action="store_true", help="nao pedir confirmacao")
    args = parser.parse_args(argv)

    if not getattr(sys, "frozen", False):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass

    print("=" * 58)
    print("  Back to the Dawn - Traducao PT-BR")
    print("  Traducao por TRADUCOESPKG")
    print("=" * 58)

    initial = None
    if args.game_dir:
        initial = normalize_game_dir(args.game_dir)
        if initial is None:
            print(f"Caminho invalido: {args.game_dir}")
            return 1
    else:
        found = find_game_dirs()
        if found:
            initial = found[0]

    game_dir = choose_game_dir(initial, args.yes)
    if game_dir is None:
        print("Pasta nao encontrada. A traducao nao foi instalada.")
        return 1

    catalog = bundled_catalog()
    if not catalog.is_file():
        print(f"Arquivo de traducao nao encontrado: {catalog}")
        return 1

    code = install(game_dir, catalog, assume_yes=args.yes)
    if not args.yes:
        _ask("\nPressione Enter para sair...")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
