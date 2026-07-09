import json
import subprocess
from datetime import datetime


def docker(command):

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
    )

    return result.stdout.strip()


def get_containers():

    output = docker(
        'docker ps --format "{{.Names}}"'
    )

    if not output:
        return []

    return output.splitlines()


def docker_overview():

    output = docker(
        'docker ps --format "{{json .}}"'
    )

    lines = output.splitlines()

    text = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🐳 DOCKER\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n\n"
    )

    running = 0

    for line in lines:

        container = json.loads(line)

        running += 1

        text += (
            f"🟢 {container['Names']}\n"
            f"    {container['Status']}\n\n"
        )

    stopped = len(get_all_containers()) - running

    text += "━━━━━━━━━━━━━━━━━━━━━━\n\n"

    text += f"Running      {running}\n"
    text += f"Stopped      {stopped}\n\n"

    text += datetime.now().strftime("🕒 %d.%m.%Y %H:%M")

    return text


def get_all_containers():

    output = docker(
        'docker ps -a --format "{{.Names}}"'
    )

    if not output:
        return []

    return output.splitlines()


def get_container_stats(name):
    """
    Живая статистика контейнера (CPU/RAM/сеть/диск).
    Работает только для запущенных контейнеров.
    Возвращает None, если данные получить не удалось.
    """

    output = docker(
        f'docker stats {name} --no-stream --format "{{{{json .}}}}"'
    )

    if not output:
        return None

    try:
        return json.loads(output)
    except json.JSONDecodeError:
        return None


def get_container_info(name):

    output = docker(
        f'docker inspect {name}'
    )

    info = json.loads(output)[0]

    image = info["Config"]["Image"]

    state = info["State"]["Status"]

    started = info["State"]["StartedAt"]

    ports = []

    port_info = info["NetworkSettings"]["Ports"]

    if port_info:

        for container_port, host in port_info.items():

            if host:

                ports.append(
                    f"{host[0]['HostPort']} → {container_port}"
                )

    if not ports:

        ports.append("No published ports")

    text = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📦 {name}\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n\n"
    )

    if state == "running":

        text += "🟢 Running\n\n"

    else:

        text += "🔴 Stopped\n\n"

    text += f"Image\n{image}\n\n"

    text += "Ports\n"

    for port in ports:

        text += f"{port}\n"

    text += "\n"

    text += "Started\n"

    text += started[:19].replace("T", " ")

    # Живая статистика — только для запущенных контейнеров
    if state == "running":

        stats = get_container_stats(name)

        text += "\n\n"
        text += "━━━━━━━━━━━━━━━━━━━━━━\n\n"

        if stats:

            text += f"💻 CPU        {stats.get('CPUPerc', 'N/A')}\n"
            text += f"🧠 Memory     {stats.get('MemUsage', 'N/A')} ({stats.get('MemPerc', 'N/A')})\n"
            text += f"🌐 Network    {stats.get('NetIO', 'N/A')}\n"
            text += f"💾 Disk I/O   {stats.get('BlockIO', 'N/A')}\n"
            text += f"🧵 PIDs       {stats.get('PIDs', 'N/A')}"

        else:

            text += "⚠️ Не удалось получить статистику"

    return text