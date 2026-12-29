# Storage Era Calculator

A Python command-line calculator that compares a modern file or drive size with historical computer storage media.

## About

This is a learning project. You enter a size, or pick a preset, and the program reports how many units of each listed medium would be needed to hold that data. Capacities follow the labels in the program (decimal sizes such as 700 MB and 4.7 GB, and the historical 1.44 MB floppy size).

## Features

- Custom size entry, such as `4 MB`, `50 GB`, or `1.5 TB`. A bare number is treated as MB.
- Presets: smartphone photo (4 MB), local 8B AI model quantized (5 GB), 4K feature movie (20 GB), modern AAA PC game (100 GB), and 1 TB personal drive.
- Timeline of the storage media in the dataset, from 1956 to 2023.

Storage media in the program:

- 1956 IBM 350 RAMAC Hard Drive (3.75 MB)
- 1971 8-inch Floppy Disk (IBM) (80 KB)
- 1981 5.25-inch Floppy Disk (DS/DD) (360 KB)
- 1985 CD-ROM (Standard 80-min) (700 MB)
- 1987 3.5-inch High-Density Floppy (1.44 MB)
- 1995 DVD-ROM (Single-Layer) (4.7 GB)
- 2000 Early USB Flash Drive (8 MB)
- 2006 Blu-ray Disc (Single-Layer) (25 GB)
- 2013 Consumer SATA SSD (256 GB)
- 2023 M.2 NVMe SSD (2 TB)

## How to run

Python 3.10 or newer. Standard library only.

```bash
python3 storage_era_calculator.py
```

## Example output

A session that compares 4 GB:

```text
====================================================================
                 STORAGE ERA CALCULATOR (1956 - 2023)
  See how much historical hardware it takes to store modern data
====================================================================

Menu:
  1) Enter a custom file or drive size (e.g. 50 GB, 4 MB, 1.5 TB)
  2) Pick a preset modern workload
  3) Browse storage history timeline
  4) Quit

Choose an option (1-4): 1
Enter size (e.g. 50 GB, 500 MB, 2 TB): 4 GB

====================================================================
Target: 4 GB (4.00 GB)
====================================================================
Year   Storage Medium                   Unit Size  Units Needed
--------------------------------------------------------------------
1956   IBM 350 RAMAC Hard Drive         3.75 MB    1,067
1971   8-inch Floppy Disk (IBM)         80 KB      50,000
1981   5.25-inch Floppy Disk (DS/DD)    360 KB     11,112
1985   CD-ROM (Standard 80-min)         700 MB     6
1987   3.5-inch High-Density Floppy     1.44 MB    2,713
1995   DVD-ROM (Single-Layer)           4.7 GB     < 1 (85.11% full)
2000   Early USB Flash Drive            8 MB       500
2006   Blu-ray Disc (Single-Layer)      25 GB      < 1 (16.00% full)
2013   Consumer SATA SSD (256 GB)       256 GB     < 1 (1.56% full)
2023   M.2 NVMe SSD (2 TB)              2 TB       < 1 (0.20% full)
====================================================================

Menu:
  1) Enter a custom file or drive size (e.g. 50 GB, 4 MB, 1.5 TB)
  2) Pick a preset modern workload
  3) Browse storage history timeline
  4) Quit

Choose an option (1-4): 4
Goodbye!
```

## Built with

- Python 3
- Standard library (`dataclasses`, `math`)

---

[gabed5303-ops](https://github.com/gabed5303-ops)
