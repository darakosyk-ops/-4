# file_io.py - Автор: Косик Д.В. (гілка feature/file-io)

def open_file(file_name, mode):
    """Безпечне відкриття файлу з обробкою винятків."""
    try:
        file = open(file_name, mode, encoding="utf-8")
    except OSError:
        print(f"File {file_name} wasn't opened!")
        return None
    else:
        print(f"File {file_name} was opened!")
        return file


def create_source_file(file_name, lines=None):
    """Створює текстовий файл TF14_1.txt із символьних рядків різної довжини."""
    if lines is None:
        lines = [
            "Temperature is 23.5 degrees, pressure is 1013.25 hPa.\n",
            "Speed values: -5.4, 0, 12.8, and 100.55 are recorded.\n",
            "Error rate: 0.001 at test point 7.\n",
        ]

    file_w = open_file(file_name, "w")
    if file_w is not None:
        file_w.writelines(lines)
        file_w.close()
        print(f"Information was successfully added to {file_name}!")
