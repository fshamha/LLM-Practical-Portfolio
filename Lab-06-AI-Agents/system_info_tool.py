import platform

import psutil
from langchain.tools import tool


@tool
def system_information() -> str:
    """Return this computer's OS, processor, CPU cores and RAM information."""
    memory = psutil.virtual_memory()

    # Convert bytes to GiB.
    total_ram = memory.total / (1024 ** 3)
    available_ram = memory.available / (1024 ** 3)

    processor = platform.processor() or "Not available"
    physical_cores = psutil.cpu_count(logical=False)
    logical_processors = psutil.cpu_count(logical=True)

    return "\n".join([
        f"Operating system: {platform.system()} {platform.release()}",
        f"OS version: {platform.version()}",
        f"Architecture: {platform.machine()}",
        f"Processor: {processor}",
        f"Physical CPU cores: {physical_cores}",
        f"Logical processors: {logical_processors}",
        f"Total usable RAM: {total_ram:.2f} GiB",
        f"Currently available RAM: {available_ram:.2f} GiB",
    ])


if __name__ == "__main__":
    result = system_information.invoke({})
    print(result)
