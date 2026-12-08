#!/usr/bin/env python3
import argparse
import pathlib
import shutil


ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins" / "keinaufwand" / "skills"
DESTINATIONS = {
    "codex": pathlib.Path(".codex/skills"),
    "claude": pathlib.Path(".claude/skills"),
    "opencode": pathlib.Path(".config/opencode/skills"),
    "gemini": pathlib.Path(".gemini/skills"),
}


def main():
    parser = argparse.ArgumentParser(description="Install the portable keinaufwand skills.")
    parser.add_argument("harness", choices=DESTINATIONS)
    parser.add_argument("--home", type=pathlib.Path, default=pathlib.Path.home(), help=argparse.SUPPRESS)
    parser.add_argument("--force", action="store_true", help="Replace existing installations.")
    args = parser.parse_args()

    skills_dir = args.home.expanduser().resolve() / DESTINATIONS[args.harness]
    sources = sorted(path for path in SKILLS.iterdir() if (path / "SKILL.md").is_file())
    existing = [skills_dir / source.name for source in sources if (skills_dir / source.name).exists()]
    if existing and not args.force:
        parser.error(f"{', '.join(map(str, existing))} already exists; rerun with --force to replace it")

    for source in sources:
        destination = skills_dir / source.name
        if destination.exists():
            shutil.rmtree(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, destination)
        print(destination)


if __name__ == "__main__":
    main()
