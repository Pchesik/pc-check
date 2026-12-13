import platform
import datetime
import winreg
import psutil

def bytes_to_gb(bytes_value):
    return round(bytes_value / (1024 ** 3), 2)

def get_cpu_name():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
        )
        cpu_name, _ = winreg.QueryValueEx(key, "ProcessorNameString")
        winreg.CloseKey(key)
        return cpu_name.strip()
    except Exception:
        return platform.processor()

def check_system():
    print("=" * 50)
    print("                ДИАГНОСТИКА ПК")
    print("=" * 50)

    # 1. Информация о системе и точном названии процессора
    uname = platform.uname()
    print(f"Система: {uname.system} {uname.release} ({uname.machine})")
    print(f"Имя ПК: {uname.node}")
    print(f"Процессор: {get_cpu_name()}")
    print(f"Физических ядер: {psutil.cpu_count(logical=False)}")
    print(f"Логических потоков: {psutil.cpu_count(logical=True)}")
    print(f"Текущая загрузка ЦП: {psutil.cpu_percent(interval=1)}%")

    # 2. Время работы без перезагрузки (Uptime)
    boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.datetime.now() - boot_time
    print(f"Работает без перезагрузки: {str(uptime).split('.')[0]}")

    # 3. Оперативная память (ОЗУ)
    ram = psutil.virtual_memory()
    print("-" * 50)
    print(f"Оперативная память (ОЗУ): {bytes_to_gb(ram.total)} ГБ")
    print(f"Занято ОЗУ: {bytes_to_gb(ram.used)} ГБ ({ram.percent}%)")
    if ram.percent > 85:
        print("ВНИМАНИЕ: Мало свободной оперативной памяти!")

    # 4. Проверка всех дисков и разделов
    print("-" * 50)
    print("Состояние дисков:")
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            free_gb = bytes_to_gb(usage.free)
            total_gb = bytes_to_gb(usage.total)
            print(
                f"Диск {partition.device} ({partition.fstype}): "
                f"свободно {free_gb} ГБ из {total_gb} ГБ (занято {usage.percent}%)"
            )
            if usage.percent > 85:
                print(f"   ВНИМАНИЕ: На диске {partition.device} критически мало места!")
        except PermissionError:
            continue

    print("=" * 50)
    input("Нажмите Enter для выхода...")

if __name__ == "__main__":
    check_system()
