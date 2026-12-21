# number_parser.py - Автор: Косик С.В. (гілка feature/parser)
from file_io import open_file


def extract_real_numbers(src_file, dst_file):
    """Читає src_file, знаходить усі дійсні числа та записує їх у dst_file."""
    real_numbers = []
    file_r = open_file(src_file, "r")
    if file_r is None:
        return real_numbers

    file_w = open_file(dst_file, "w")
    if file_w is None:
        file_r.close()
    else:
        for line in file_r:
            for word in line.split():
                clean_word = word.strip(".,;:!?()[]{}")
                # float() приймає також слова nan та inf, тому потрібна цифра
                if not any(ch.isdigit() for ch in clean_word):
                    continue
                try:
                    float(clean_word)
                    real_numbers.append(clean_word)
                except ValueError:
                    pass

        file_w.write(" ".join(real_numbers) + ("\n" if real_numbers else ""))
        file_r.close()
        file_w.close()
        print("Files were closed!")
    return real_numbers


def find_max_number(file_name):
    """Читає числа з file_name і знаходить найбільше значення."""
    print("-" * 40)
    file_r = open_file(file_name, "r")
    if file_r is not None:
        content = file_r.read().strip()
        print(f"Знайдені дійсні числа у файлі {file_name}:")
        print(content if content else "(порожньо)")

        numbers = [float(x) for x in content.split()]
        file_r.close()
        print(f"File {file_name} was closed!")

        if numbers:
            max_value = max(numbers)
            print(f"Найбільше значення серед записаних чисел: {max_value}")
            return max_value
        else:
            print("Файл не містить чисел.")
            return None
