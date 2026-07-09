import os
import shutil
import psutil
import time


def get_server_status():

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = shutil.disk_usage("/")

    load = os.getloadavg()

    uptime = int(time.time() - psutil.boot_time())

    days = uptime // 86400
    hours = (uptime % 86400) // 3600

    text = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🖥 SERVNIK\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n\n"
    )

    text += "🟢 Online\n\n"

    text += f"💻 CPU        {cpu:.1f}%\n"
    text += f"🧠 Memory     {memory.used / 1024**3:.1f} / {memory.total / 1024**3:.1f} GB ({memory.percent:.0f}%)\n"
    text += f"💾 Disk       {disk.used / 1024**3:.1f} / {disk.total / 1024**3:.1f} GB ({disk.used / disk.total * 100:.0f}%)\n\n"

    text += "━━━━━━━━━━━━━━━━━━━━━━\n\n"

    text += "🌡 Load\n\n"
    text += f"1 min         {load[0]:.2f}\n"
    text += f"5 min         {load[1]:.2f}\n"
    text += f"15 min        {load[2]:.2f}\n\n"

    text += "━━━━━━━━━━━━━━━━━━━━━━\n\n"

    text += "⏱ Uptime\n\n"
    text += f"{days} days {hours} hours\n\n"

    text += "━━━━━━━━━━━━━━━━━━━━━━"

    return text