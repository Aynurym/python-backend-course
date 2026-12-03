from datetime import date

name = input("Атыңыз кім? ")
birth_year = int(input("Туған жылыңыз: "))

current_year = date.today().year
age = current_year - birth_year

print(f"Сәлем, {name}!")
print(f"Биылғы жылдың соңына қарай сізге {age} жас толады.")