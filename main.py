while True:
    try:
        first_number = int(input("First number: "))
        break
    except ValueError:
        print("Only integers are allowed")
result = 0
second_number = 0

def get_number():
    return int(input("Enter the second number: "))

def addiction():
    got_number = get_number()
    result = first_number + got_number
    print(result)
    return(result) #Каждая функция возращает результат который затем присваевается first_number
def substraction():
    got_number = get_number()
    result = first_number - got_number
    print(result)
    return (result)
def multiplication():
    got_number = get_number()
    result = first_number * got_number
    print(result)
    return(result)
def division():
    while True: #Пока человек не введет правильное значение программа продолжит перезапускатся
        try:
            got_number = get_number()
            result = first_number / got_number
            print(result)
            return(result) #return обрывает бесконечный цикл и возращает значение
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError:
            print("Only integers are allowed")

def power_of_two():
    result = first_number ** 2
    print(result)
    return(result)

#система подбора функции на основе словаря. текстовое значение - функция
commands = {
    "addiction": addiction,
    "substraction": substraction,
    "multiplication": multiplication,
    "division": division,
    "power_of_two": power_of_two
}

while True:
    operation = input("Operation: ")

    if operation == "equals": #если операция equals, она выполняется без дополнительных функций
        print(first_number)
        break

    command = commands.get(operation.lower().strip()) #Превращение полученного значения в функцию производится здесь. Команда конвертируется в нижний реестр и очищяется от пробелов
    try:
        first_number = command() #Вызов функции производится здесь
    except TypeError:
        print("Enter a valid operation")


#старая система подбора функции
    # if operation == "addiction":
    #     first_number = addiction()
    # if operation == "substraction":
    #     first_number = addiction()
    # if operation == "division":
    #     first_number = division()
    # if operation == "multiplication":
    #     first_number = multiplication()
    # if operation == "power_of_two":
    #     first_number = power_of_two()


