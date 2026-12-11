# Rin Extensions

Aniyomi-compatible anime extensions for **Rin** (and other Aniyomi/Anikku-compatible players).

These extensions add new anime sources that are not present in the upstream
Yuzono repository. Source sites were selected from
[EverythingMoe](https://everythingmoe.com/):

| Extension | Language | Website |
|-----------|----------|---------|
| Miruro.tv | en | https://www.miruro.tv |
| AniLight | en | https://anilight.live |
| AniSnatch | en | https://anisnatch.top |
| Animex | all | https://animex.one |

## Install

In Rin, open **Settings → Extensions → Anime → Repositories** and add:

```
https://raw.githubusercontent.com/Itzarataka/Rin-extensions/repo/index.min.json
```

The repository provides both the legacy `index.min.json` format and the
standard `apk/` + `icon/` layout used by Aniyomi-compatible apps.

## Build

Requirements: JDK 17+ (JDK 21 tested), Android SDK Platform 37 and Build-Tools.

```bash
echo "sdk.dir=/path/to/android-sdk" > local.properties
./gradlew :src:en:miruro:assembleRelease \
          :src:en:anilight:assembleRelease \
          :src:en:anisnatch:assembleRelease \
          :src:all:animex:assembleRelease
```

APKs are written to `src/<lang>/<name>/build/outputs/apk/release/`.

To regenerate the extension repository (`apk/`, `icon/`, `index.min.json`):

```bash
python3 tools/generate_repo.py
```

## Credits and license

The build tooling and extension architecture are derived from
[yuzono/anime-extensions](https://github.com/yuzono/anime-extensions) and
[salmanbappi/sb-extensions-source](https://github.com/salmanbappi/sb-extensions-source),
both licensed under the Apache License 2.0. See [NOTICE.md](NOTICE.md).

The extensions are distributed under the Apache License 2.0. See [LICENSE](LICENSE).

## Disclaimer

This repository contains source code only. It does not host, upload, or
distribute any anime or other copyrighted media. All media is provided by
third-party websites that are not affiliated with this project. You are
responsible for complying with the laws of your country.
