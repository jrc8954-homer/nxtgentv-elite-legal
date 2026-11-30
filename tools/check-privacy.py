"""Pins the ad disclosure on the privacy page (the Play and Amazon listings link here).

Mirrors PrivacyAdsDisclosureTest in NxtGenTv_Elite (server StaticPages.kt): the same
required phrases, and the old "no advertising" lines must not come back.
"""
import pathlib
import sys

PAGE = pathlib.Path(__file__).resolve().parent.parent / "index.html"

REQUIRED = [
    "Google AdMob",
    "Google Interactive Media Ads",
    "advertising ID",
    "fraud prevention",
    "consent",
    "Any plan removes ads and stops the ad services from starting",
    "The website edition has no ads",
    "What you watch never leaves your device",
]

FORBIDDEN = [
    "no advertising",
    "No advertising.",
    "No analytics or tracking SDKs",
    "collects no data from anyone",
    "Nothing exists anywhere else to delete",
]


def main() -> int:
    text = PAGE.read_text(encoding="utf-8")
    missing = [p for p in REQUIRED if p not in text]
    stale = [p for p in FORBIDDEN if p in text]
    for p in missing:
        print(f"MISSING: {p}")
    for p in stale:
        print(f"STALE: {p}")
    if missing or stale:
        return 1
    print(f"privacy page OK: {len(REQUIRED)} required phrases present, {len(FORBIDDEN)} stale phrases absent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
