import random
import string

def generate_password(length):
   	characters	=	string.ascii_letters + string.digits +	"!@#$%"
   	password = "".join(random.choice(characters) for _ in range(length))
   	return password
	
print("=== Генератор паролей ===")
user_length = int(input("Введите длину пароля (например, 12) : "))

if	user_length < 6:
	print("Ошибка: пароль должен быть не короче 6 символов.")
else:
		print("Ваши новые пароли:")
		for	i	in	range(1, 4):
			new_password = generate_password(user_length)
			print(f"{i}. {new_password}")