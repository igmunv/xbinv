from dataclasses import dataclass
import subprocess

@dataclass
class e_ident_class:
	ei_mag0: int
	ei_mag1: int
	ei_mag2: int
	ei_mag3: int
	ei_class: int
	ei_data: int
	ei_version: int
	ei_osabi: int
	ei_abiversion: int
	ei_pad: int
	ei_nident: int

@dataclass
class elf_header:
	e_ident: e_ident_class
	

def print_byte(byte, end=1):
	print(f"{byte:02x}", end=" "*end)

def view_elf_header(file_path):
	with open(file_path, "rb") as f:
		binary_data = f.read()

	# magic
	E_IDENT_SIZE = 16
	e_ident = ""
	for i in range(E_IDENT_SIZE):
		e_ident += f"{binary_data[i]:02x} "
	print(magic)
	print("elf")

def view_source_mode(file_path):

	byte_count = 16
	result_text = ""

	with open(file_path, "rb") as f:
		binary_data = f.read()

		num = 0
		spl = 0
		string_buffer = ""

		result_text += ("| " + ("Address ") +  " | " + (" "*22+"Bytes"+" "*21) + " | " + (" "*4 + "Strings" + " "*5) + " |") + "\n"
		result_text += "|" + ("-" * (10) + "|" + ("-" * (45+5)) + "|" + ("-" * (11+7))) + "|\n"

		for byte in binary_data:

			# Вывод символов, переход на новую строку и вывод адреса
			if (num % byte_count) == 0:

				if num > 0:
					result_text += "| "
				result_text += string_buffer
				if num > 0:
					result_text += " |\n"

				spl = 0
				string_buffer = ""

				result_text += f"| {num:08x} | "

			# Разделитель
			if spl == int(byte_count/2):
				result_text += " "

			# Вывод байта
			result_text += f"{byte:02x} "

			# Преобразование байта в символ ASCII
			if byte >= 33 and byte <= 126:
				string_buffer += chr(byte)
			else:
				string_buffer += "."

			# Увеличение счётчиков
			num+=1
			spl+=1

	#print(result_text)
	less_process = subprocess.run(["less"], input=result_text, text=True, check=True)


def main():
	MODES = [
	{"desc": "View source bytes", "func": view_source_mode},
	{"desc": "View ELF header", "func": view_elf_header}
	]
	file_path = input("File: ")
	print("All modes:")
	for mnum, mdict in enumerate(MODES):
		print(f"{mnum}. {mdict['desc']}")
	mode = int(input("Mode: "))
	MODES[mode]['func'](file_path)


if __name__ == "__main__":
	main()
