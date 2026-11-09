import platform
import sys
from datetime import datetime, timezone

import psutil


def get_system_info():
    cpu_usage = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    system_drive = (
        psutil.disk_partitions()[0].mountpoint
        if psutil.disk_partitions()
        else "C:\\"
    )

    disk = psutil.disk_usage(system_drive)

    boot_timestamp = psutil.boot_time()
    uptime_seconds = int(datetime.now().timestamp() - boot_timestamp)

    cpu_frequency = psutil.cpu_freq()

    return {
        "operating_system": {
            "name": platform.system(),
            "version": platform.version(),
            "release": platform.release(),
            "architecture": platform.machine()
        },
        "processor": {
            "name": platform.processor(),
            "physical_cores": psutil.cpu_count(logical=False),
            "logical_cores": psutil.cpu_count(logical=True),
            "usage_percent": cpu_usage,
            "frequency_mhz": (
                round(cpu_frequency.current, 2)
                if cpu_frequency else None
            )
        },
        "memory": {
            "total_gb": round(memory.total / (1024 ** 3), 2),
            "used_gb": round(memory.used / (1024 ** 3), 2),
            "available_gb": round(memory.available / (1024 ** 3), 2),
            "usage_percent": memory.percent
        },
        "swap": {
            "total_gb": round(swap.total / (1024 ** 3), 2),
            "used_gb": round(swap.used / (1024 ** 3), 2),
            "usage_percent": swap.percent
        },
        "disk": {
            "drive": system_drive,
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "used_gb": round(disk.used / (1024 ** 3), 2),
            "free_gb": round(disk.free / (1024 ** 3), 2),
            "usage_percent": disk.percent
        },
        "uptime": {
            "seconds": uptime_seconds,
            "hours": round(uptime_seconds / 3600, 2),
            "boot_time": datetime.fromtimestamp(
                boot_timestamp
            ).astimezone().isoformat()
        },
        "python_version": sys.version.split()[0],
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def get_running_processes(limit: int = 15):
    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "status", "memory_percent"]
    ):
        try:
            info = process.info

            processes.append({
                "pid": info["pid"],
                "name": info["name"],
                "status": info["status"],
                "memory_percent": round(
                    info["memory_percent"] or 0, 2
                )
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda process: process["memory_percent"],
        reverse=True
    )

    return processes[:limit]
