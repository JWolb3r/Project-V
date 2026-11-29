"""Physical host memory at attempt start, in bytes."""

import ctypes
import sys
from pathlib import Path
from threading import Event, Thread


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


def process_rss():
    if sys.platform == "win32":
        from ctypes import wintypes

        class Counters(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
                (name, ctypes.c_size_t) for name in (
                    "peak_working_set", "working_set", "peak_paged", "paged",
                    "peak_nonpaged", "nonpaged", "pagefile", "peak_pagefile",
                )
            ]

        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        current = ctypes.windll.kernel32.GetCurrentProcess
        current.restype = wintypes.HANDLE
        read = ctypes.windll.psapi.GetProcessMemoryInfo
        read.argtypes = (wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD)
        if not read(current(), ctypes.byref(counters), counters.cb):
            raise OSError("GetProcessMemoryInfo failed")
        return int(counters.working_set), "GetProcessMemoryInfo.WorkingSetSize"
    if sys.platform.startswith("linux"):
        for line in Path("/proc/self/status").read_text(encoding="ascii").splitlines():
            if line.startswith("VmRSS:"):
                _, value, unit = line.split()
                if unit == "kB":
                    return int(value) * 1024, "/proc/self/status VmRSS"
                break
    raise OSError("Process resident memory is unavailable on this platform")


class ResidentMemorySample:
    """Sample this process during a single operation, without retaining a time series."""

    interval_seconds = 0.01

    def __enter__(self):
        self.start = self.peak = self.source = None
        self.count = 0
        self.stop = Event()
        self.thread = None
        self.sample()
        self.start = self.peak
        if self.start is not None:
            self.thread = Thread(target=self.sample_periodically, daemon=True)
            self.thread.start()
        return self

    def sample(self):
        try:
            rss, self.source = process_rss()
        except (OSError, ValueError):
            return
        self.peak = rss if self.peak is None else max(self.peak, rss)
        self.count += 1

    def sample_periodically(self):
        while not self.stop.wait(self.interval_seconds):
            self.sample()

    def __exit__(self, *_):
        if self.thread is not None:
            self.stop.set()
            self.thread.join()
            self.sample()

    def metrics(self):
        return {
            "partition_memory_bytes": None if self.start is None else self.peak - self.start,
            "partition_memory_rss_start_bytes": self.start,
            "partition_memory_rss_peak_bytes": self.peak,
            "partition_memory_source": self.source,
            "partition_memory_samples": self.count,
            "partition_memory_interval_seconds": self.interval_seconds,
        }
