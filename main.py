# main.py - Інтеграція (Косик Д.В. та Косик С.В.)
from file_io import create_source_file
from number_parser import extract_real_numbers, find_max_number

if __name__ == "__main__":
    file1_name = "TF14_1.txt"
    file2_name = "TF14_2.txt"

    create_source_file(file1_name)
    extract_real_numbers(file1_name, file2_name)
    find_max_number(file2_name)
