
def main():
	view_source_mode()

def print_byte(byte, end=1):
	print(f"{byte:02x}", end=" "*end)

def view_source_mode():

	byte_count = 16
	file_path = "../kosmos/output/kernel.elf"

	with open(file_path, "rb") as f:
		binary_data = f.read()

		num = 0
		spl = 0
		string_buffer = ""

		for byte in binary_data:

			# Вывод символов, переход на новую строку и вывод адреса
			if (num % byte_count) == 0:

				print(" | ", end="")
				print(string_buffer, end="")

				spl = 0
				string_buffer = ""

				print(f"\n0x{num:08x}:", end=" ")

			# Разделитель
			if spl == int(byte_count/2):
				print(" ", end="")

			# Вывод байта
			print_byte(byte)

			# Преобразование байта в символ ASCII
			if byte >= 33 and byte <= 126:
				string_buffer += chr(byte)
			else:
				string_buffer += "."

			# Увеличение счётчиков
			num+=1
			spl+=1

		print()


if __name__ == "__main__":
	main()
