"""Call a capped Bitcoin rebound to $49,820 on December 18, 2026.

Short covering and spot dip-buying after the early December washout lift price.
Thin December liquidity and supply near $50,000 limit its upside.
"""

import errno
from pathlib import Path


ENTRY = (
    "Bitcoin $49,820 Friday Dec 18, 2026: short covering/spot dip-buying after "
    "early-December washout lifts BTC, capped by thin liquidity under $50k supply."
)


def main():
    """Write the single-line entry, with a local fallback for restricted runs."""
    assert 1 <= len(ENTRY) <= 160
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError as error:
        if error.errno not in (errno.EACCES, errno.EPERM, errno.EROFS):
            raise
        destination = Path("output/entry.txt")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
