# NOTICE

Rin Extensions is derived from the following open-source projects:

- **yuzono/anime-extensions** — https://github.com/yuzono/anime-extensions
  (Apache License 2.0). Extension framework, Gradle build logic, core library
  and the original implementations of the AniLight and Miruro integrations.
- **salmanbappi/sb-extensions-source** — https://github.com/salmanbappi/sb-extensions-source
  (Apache License 2.0). A fork of the above that provided the Miruro,
  AniSnatch, AniLight and Animex extension modules used here.
- **Aniyomi / Tachiyomi** — the extension API and application architecture.

The files in this repository retain their original Apache-2.0 license. The
original copyright notices and license text are preserved in [LICENSE](LICENSE).

## Changes in this repository

- Reduced the source tree to the four extensions listed in the README.
- Upgraded the Android Gradle Plugin to 9.5.3 so builds work on both x86_64
  and arm64 hosts.
- Added `tools/generate_repo.py` for publishing this repository's own
  `index.min.json`.
- Added this NOTICE and a revised README.
