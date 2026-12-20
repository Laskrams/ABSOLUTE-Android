
FROM ghcr.io/kivy/buildozer:latest

USER root

# Dépendances Python pour Python 3.14
RUN python3 -m pip install --no-cache-dir \
    legacy-cgi \
    setuptools \
    cython==0.29.34

# Correction du filtrage des versions Android Build Tools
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
    raise SystemExit("Buildozer source not found")

path.write_text(source.replace(old, new, 1))
PY

# Préparation des licences Android
RUN mkdir -p /opt/android-sdk/licenses && \
    printf '%s\n' \
    '8933bad161af4178b1185d1a37fbf41ea5269c55' \
    'd56f5187479451eabf01fb78af6dfcb131a6481e' \
    '24333f8a63b6825ea9c5514f83c2829b004d1fee' \
    > /opt/android-sdk/licenses/android-sdk-license

USER root
