#!/usr/bin/env python3
"""Storage Era Calculator — compare modern data sizes against historical computer storage."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class StorageMedium:
    year: int
    name: str
    capacity_bytes: int
    unit_label: str
    note: str


# Capacities use standard decimal or historical convention noted in unit_label.
MEDIA: list[StorageMedium] = [
    StorageMedium(
        year=1956,
        name="IBM 350 RAMAC Hard Drive",
        capacity_bytes=3_750_000,
        unit_label="3.75 MB",
        note="First commercial hard disk drive; weighed about 1,000 kg (over 2,000 lbs).",
    ),
    StorageMedium(
        year=1971,
        name='8-inch Floppy Disk (IBM)',
        capacity_bytes=80_000,
        unit_label="80 KB",
        note="Early removable magnetic diskette created at IBM.",
    ),
    StorageMedium(
        year=1981,
        name='5.25-inch Floppy Disk (DS/DD)',
        capacity_bytes=360_000,
        unit_label="360 KB",
        note="Common floppy format for early IBM PCs.",
    ),
    StorageMedium(
        year=1987,
        name='3.5-inch High-Density Floppy',
        capacity_bytes=1_474_560,
        unit_label="1.44 MB",
        note="Hard-shell pocket diskette that inspired the modern 'Save' icon.",
    ),
    StorageMedium(
        year=1985,
        name="CD-ROM (Standard 80-min)",
        capacity_bytes=700_000_000,
        unit_label="700 MB",
        note="Optical disc that replaced stacks of floppies for software and games.",
    ),
    StorageMedium(
        year=1995,
        name="DVD-ROM (Single-Layer)",
        capacity_bytes=4_700_000_000,
        unit_label="4.7 GB",
        note="Held nearly 7x more data than a CD on the same size disc.",
    ),
    StorageMedium(
        year=2000,
        name="Early USB Flash Drive",
        capacity_bytes=8_000_000,
        unit_label="8 MB",
        note="First mainstream pocket solid-state USB drives (e.g., DiskOnKey / ThumbDrive).",
    ),
    StorageMedium(
        year=2006,
        name="Blu-ray Disc (Single-Layer)",
        capacity_bytes=25_000_000_000,
        unit_label="25 GB",
        note="Used a blue-violet laser for much denser optical storage.",
    ),
    StorageMedium(
        year=2013,
        name="Consumer SATA SSD (256 GB)",
        capacity_bytes=256_000_000_000,
        unit_label="256 GB",
        note="Brought fast flash storage with no moving parts into everyday PCs.",
    ),
    StorageMedium(
        year=2023,
        name="M.2 NVMe SSD (2 TB)",
        capacity_bytes=2_000_000_000_000,
        unit_label="2 TB",
        note="Gum-stick-sized PCIe flash drive reaching multi-GB/s speeds.",
    ),
]

PRESETS: dict[str, tuple[str, int]] = {
    "1": ("Smartphone photo (4 MB)", 4_000_000),
    "2": ("Local 8B AI model quantized (5 GB)", 5_000_000_000),
    "3": ("4K feature movie (20 GB)", 20_000_000_000),
    "4": ("Modern AAA PC game (100 GB)", 100_000_000_000),
    "5": ("1 TB personal drive (1 TB)", 1_000_000_000_000),
}

UNITS: dict[str, int] = {
    "B": 1,
    "KB": 1_000,
    "MB": 1_000_000,
    "GB": 1_000_000_000,
    "TB": 1_000_000_000_000,
}


def parse_size(text: str) -> int:
    """Parse a size like '50 GB', '4MB', or '1.5 TB' into bytes."""
    cleaned = text.strip().upper().replace(",", "")
    if not cleaned:
        raise ValueError("Empty size.")

    num_part = ""
    unit_part = ""
    for ch in cleaned:
        if ch.isdigit() or ch == ".":
            if unit_part:
                raise ValueError("Invalid size format.")
            num_part += ch
        elif not ch.isspace():
            unit_part += ch

    if not num_part:
        raise ValueError("Missing numeric value.")

    value = float(num_part)
    if value <= 0:
        raise ValueError("Size must be greater than zero.")

    unit = unit_part or "MB"
    if unit not in UNITS:
        raise ValueError(f"Unknown unit '{unit}'. Use B, KB, MB, GB, or TB.")

    return int(round(value * UNITS[unit]))


def format_bytes(num_bytes: int) -> str:
    for unit in ("TB", "GB", "MB", "KB", "B"):
        scale = UNITS[unit]
        if num_bytes >= scale:
            val = num_bytes / scale
            return f"{val:.2f} {unit}" if val < 100 and unit != "B" else f"{val:,.0f} {unit}"
    return f"{num_bytes} B"


def compare_size(label: str, size_bytes: int) -> None:
    print("\n" + "=" * 68)
    print(f"Target: {label} ({format_bytes(size_bytes)})")
    print("=" * 68)
    print(f"{'Year':<6} {'Storage Medium':<32} {'Unit Size':<10} {'Units Needed'}")
    print("-" * 68)
    for m in sorted(MEDIA, key=lambda item: item.year):
        if size_bytes >= m.capacity_bytes:
            count = math.ceil(size_bytes / m.capacity_bytes)
            needed = f"{count:,}"
        else:
            pct = (size_bytes / m.capacity_bytes) * 100
            needed = f"< 1 ({pct:.2f}% full)"
        print(f"{m.year:<6} {m.name:<32} {m.unit_label:<10} {needed}")
    print("=" * 68)


def show_history() -> None:
    print("\n" + "=" * 68)
    print("COMPUTER STORAGE HISTORY (1956 - 2023)")
    print("=" * 68)
    for m in sorted(MEDIA, key=lambda item: item.year):
        print(f"{m.year} | {m.name} ({m.unit_label})")
        print(f"     {m.note}")
    print("=" * 68)


def main() -> None:
    print("====================================================================")
    print("                 STORAGE ERA CALCULATOR (1956 - 2023)")
    print("  See how much historical hardware it takes to store modern data")
    print("====================================================================")

    while True:
        print("\nMenu:")
        print("  1) Enter a custom file or drive size (e.g. 50 GB, 4 MB, 1.5 TB)")
        print("  2) Pick a preset modern workload")
        print("  3) Browse storage history timeline")
        print("  4) Quit")

        try:
            choice = input("\nChoose an option (1-4): ").strip().lower()
        except EOFError:
            break

        if choice == "1":
            try:
                raw = input("Enter size (e.g. 50 GB, 500 MB, 2 TB): ")
                size_bytes = parse_size(raw)
                compare_size(raw.strip(), size_bytes)
            except EOFError:
                break
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            print("\nPresets:")
            for key, (label, _) in PRESETS.items():
                print(f"  {key}) {label}")
            try:
                pick = input("Pick a preset (1-5): ").strip()
            except EOFError:
                break
            if pick in PRESETS:
                label, size_bytes = PRESETS[pick]
                compare_size(label, size_bytes)
            else:
                print("Please choose a preset from 1 to 5.")
        elif choice == "3":
            show_history()
        elif choice in ("4", "q", "quit"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
