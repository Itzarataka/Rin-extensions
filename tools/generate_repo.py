#!/usr/bin/env python3
"""Collect built extension APKs and generate an Aniyomi-compatible repo."""

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT / "repo"
APK_DIR = REPO / "apk"
ICON_DIR = REPO / "icon"

ICON_PREFERENCE = (
    "res/mipmap-xxxhdpi/ic_launcher.png",
    "res/drawable-xxhdpi/icon.png",
    "res/drawable-xxhdpi/ic_launcher.png",
    "res/drawable/ic_launcher.png",
    "res/mipmap-xxhdpi/ic_launcher.png",
)


def find_icon(module: Path) -> Path | None:
    for rel in ICON_PREFERENCE:
        candidate = module / rel
        if candidate.is_file():
            return candidate
    icons = sorted(module.glob("res/**/*.png"), key=lambda p: p.stat().st_size, reverse=True)
    return icons[0] if icons else None


def main() -> None:
    if REPO.exists():
        shutil.rmtree(REPO)
    APK_DIR.mkdir(parents=True)
    ICON_DIR.mkdir(parents=True)

    entries = []
    for info_file in sorted(ROOT.glob("src/*/*/build/keiyoushi-source-info.json")):
        module = info_file.parent.parent
        info = json.loads(info_file.read_text(encoding="utf-8"))

        apk = module / "build/outputs/apk/release" / f"aniyomi-{module.parent.name}.{module.name}-v{info['versionName']}-release.apk"
        if not apk.is_file():
            apks = list((module / "build/outputs/apk/release").glob("*.apk"))
            if not apks:
                print(f"skip (no apk): {module}")
                continue
            apk = apks[0]

        apk_name = apk.name.replace("-release.apk", ".apk").replace("-debug.apk", ".apk")
        shutil.copy2(apk, APK_DIR / apk_name)

        icon = find_icon(module)
        if icon:
            shutil.copy2(icon, ICON_DIR / f"{info['packageName']}.png")

        content_warning = int(info.get("contentWarning", 1))
        sources = []
        for source in info.get("sources", []):
            sources.append(
                {
                    "name": source.get("name", ""),
                    "lang": source.get("lang", ""),
                    "id": int(source.get("id", 0)),
                    "baseUrl": source.get("baseUrl", ""),
                }
            )
        lang = sources[0]["lang"] if sources else module.parent.name

        entries.append(
            {
                "name": f"Aniyomi: {info['name']}",
                "pkg": info["packageName"],
                "apk": apk_name,
                "lang": lang,
                "code": int(info["versionCode"]),
                "version": info["versionName"],
                "nsfw": 1 if content_warning >= 2 else 0,
                "contentRating": content_warning,
                "extensionLib": str(info.get("extensionLib", "16")),
                "isTorrent": bool(info.get("isTorrent", False)),
                "torrent": 1 if info.get("isTorrent", False) else 0,
                "sources": sources,
            }
        )

    entries.sort(key=lambda entry: entry["name"].lower())
    index = REPO / "index.min.json"
    index.write_text(
        json.dumps(entries, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"Wrote {index} with {len(entries)} extensions")
    for entry in entries:
        print(f"  - {entry['name']} ({entry['apk']})")


if __name__ == "__main__":
    main()
