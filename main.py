import numpy as np
from calculations import square, cube, sine, cosine, exp_func
from visualization import plot_function, print_table

if __name__ == "__main__":
    # Ввод параметров
    a = float(input("Введите начало диапазона a: "))
    b = float(input("Введите конец диапазона b: "))
    step = float(input("Введите шаг: "))

    functions = {
        "1": ("x^2", square),
        "2": ("x^3", cube),
        "3": ("sin(x)", sine),
        "4": ("cos(x)", cosine),
        "5": ("exp(x)", exp_func)
    }

    print("Выберите функцию:")
    for key, (name, _) in functions.items():
        print(f"{key}: {name}")

    choice = input("Ваш выбор: ")

    if choice not in functions:
        print("Неверный выбор функции!")
        exit()

    func_name, func = functions[choice]

    # Вычисление векторов X, Y
    X = np.arange(a, b, step)
    Y = [func(x) for x in X]

    # Вывод таблицы и графика
    print_table(X, Y)
    plot_function(X, Y, func_name)