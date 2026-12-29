"""Check the adapter harness, MCU pin map and optional KiCad ERC/DRC."""
import argparse
import csv
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware"


def rows(name):
    with (HW / "tables" / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.reader(stream, delimiter=";"))[1:]


def check_tables():
    gpio = rows("GPIO.csv")
    pins = {num: [pin, net] for num, pin, net in gpio}
    if len(gpio) != 100 or set(pins) != set(map(str, range(1, 101))):
        raise ValueError("GPIO.csv must cover each LQFP100 pin exactly once")
    harness = rows("Harness.csv")
    pairs = {(r[0], r[1]): r for r in harness}
    expected = {(j, str(i)) for j, count in (("J1", 10), ("J2", 14), ("J3", 14))
                for i in range(1, count * 2, 2)}
    if set(pairs) != expected or len(harness) != len(expected):
        raise ValueError("Missing or repeated IDC signal")
    for row in rows("Mapping.csv"):
        drive, signal, ret, label, j, pin, gnd, net, mcu, gpio_name, index = row
        if pairs.pop((j, pin)) != [j, pin, gnd, drive, signal, ret, label, net]:
            raise ValueError(f"{j}.{pin}: Mapping.csv vs Harness.csv")
        if int(gnd) != int(pin) + 1 or pins.get(index) != [gpio_name, mcu]:
            raise ValueError(f"{j}.{pin}: check GND and GPIO {index} ({mcu})")
    if pairs:
        raise ValueError(f"Unmapped signals: {pairs}")
    print("OK: 38 IDC signals, 100 MCU pins")


def check_kicad(cli):
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    for check, suffix, options in [
        ("erc", "sch", []),
        ("drc", "pcb", ["--refill-zones", "--schematic-parity"]),
    ]:
        source = HW / "kicad" / f"CM5300_F407.kicad_{suffix}"
        report = out / f"{check}.json"
        subprocess.run([cli, suffix, check, *options, "--format", "json",
                        "-o", str(report), str(source)], check=True)
        data = json.loads(report.read_text(encoding="utf-8-sig"))
        findings = [item for section in data.get("sheets", [data])
                    for item in section["violations"]]
        errors = sum(item["severity"] == "error" for item in findings)
        warnings = sum(item["severity"] == "warning" for item in findings)
        for group in ("unconnected_items", "schematic_parity"):
            errors += len(data.get(group, []))
        print(f"{check.upper()}: {errors} errors, {warnings} warnings ({report})")
        if errors:
            raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kicad", nargs="?", const="kicad-cli", metavar="CLI")
    args = parser.parse_args()
    check_tables()
    if args.kicad:
        check_kicad(args.kicad)
