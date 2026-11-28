"""Physical host memory at attempt start, in bytes."""

import ctypes
import sys
from pathlib import Path


def host_memory():
    try:
        if sys.platform == "win32":
            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("length", ctypes.c_uint32), ("load", ctypes.c_uint32),
                    ("total_phys", ctypes.c_uint64), ("avail_phys", ctypes.c_uint64),
                    ("total_page", ctypes.c_uint64), ("avail_page", ctypes.c_uint64),
                    ("total_virtual", ctypes.c_uint64), ("avail_virtual", ctypes.c_uint64),
                    ("avail_extended_virtual", ctypes.c_uint64),
                ]

            status = MemoryStatus()
            status.length = ctypes.sizeof(status)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                raise OSError("GlobalMemoryStatusEx failed")
            return {"source": "GlobalMemoryStatusEx", "total_bytes": status.total_phys,
                    "available_bytes": status.avail_phys}
        if sys.platform.startswith("linux"):
            values = {}
            for line in Path("/proc/meminfo").read_text(encoding="ascii").splitlines():
                name, value = line.split(":", 1)
                if name in {"MemTotal", "MemAvailable"}:
                    count, unit = value.split()
                    if unit != "kB":
                        raise ValueError("Unexpected unit in /proc/meminfo")
                    values[name] = int(count) * 1024
            return {"source": "/proc/meminfo", "total_bytes": values["MemTotal"],
                    "available_bytes": values["MemAvailable"]}
    except (OSError, KeyError, ValueError) as exc:
        reason = str(exc)
    else:
        reason = f"Unsupported platform: {sys.platform}"
    return {"source": None, "total_bytes": None, "available_bytes": None, "reason": reason}
