FROM ghcr.io/kivy/buildozer:latest

USER root

RUN python3 - <<'PY'
from pathlib import Path
import buildozer.targets.android as android

path = Path(android.__file__)
source = path.read_text()

old = "            build_tools_versions.append(parse(version))"
new = """            parsed_version = parse(version)
            if not parsed_version.is_prerelease:
                build_tools_versions.append(parsed_version)"""

if old not in source:
    raise SystemExit("Erreur : code Buildozer inattendu, correction non appliquee.")

path.write_text(source.replace(old, new, 1))
print("Correction Buildozer appliquee.")
PY
