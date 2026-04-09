import traceback

import matplotlib.pyplot as plt
import solver

def read_input():
    while True:
        while True:
            line = input("Выберите режим ввода (клавиатура или файл) [k/f]: ").strip()
            if line == "f":
                mode = "file"
                break
            elif line == "k":
                mode = "keyboard"
                break
            else:
                print("Неверный ввод")
        if mode == "file":
            while True:
                print("Файл должен содержать 8 - 12 точек, каждая строка - координаты x и y через пробел")
                line = input("Укажите имя файла: ").strip()
                try:
                    with open(line, "r") as f:
                        lines = f.readlines()
                        x, y = [], []
                        for line in lines:
                            xi, yi = map(float, line.split())
                            x.append(xi)
                            y.append(yi)
                except Exception:
                    print("Ошибка, попробуйте еще раз")
                if len(x) < 8 or len(x) > 12:
                    print("Ошибка, попробуйте еще раз")
                else:
                    break
        if mode == "keyboard":
            while True:
                print("Для окончания ввода введите stop\nНеобходимо ввести 8 - 12 точек, каждая строка - координаты x и y через пробел")
                stop = False
                x, y = [], []
                while not stop:
                    words = input().split()
                    if words[0] == "stop":
                        stop = True
                    elif len(words) == 2:
                        try:
                            xi, yi = float(words[0]), float(words[1])
                            x.append(xi)
                            y.append(yi)
                        except Exception:
                            print("Некорректные координаты")
                if len(x) < 8 or len(x) > 12:
                    print("Неверное количество точек")
                else:
                    break

        functions = {}
        min_sko = 10 ** 9
        best_func = ""

        try:
            print("")
            function, params = solver.find_linear(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            r, r_msg = solver.find_r(x, y)
            print("Линейная аппроксимация")
            print("f(x) = a * x + b")
            print(f"Коэффициенты (a, b): {params[0]:.4f}, {params[1]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент корреляции Пирсона: {r:.4f}, {r_msg}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Линейная"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "линейная"
            print("")
        except Exception:
            print("")
            print("Метод линейной аппроксимации неприменим")
            print("")

        try:
            print("")
            function, params = solver.find_quad(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            print("Квадратичная аппроксимация")
            print("f(x) = a0 + a1 * x + a2 * x^2")
            print(f"Коэффициенты (a0, a1, a2): {params[0]:.4f}, {params[1]:.4f}, {params[2]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Квадратичная"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "квадратичная"
            print("")
        except Exception:
            print("")
            print("Метод квадратичной аппроксимации неприменим")
            print("")

        try:
            print("")
            function, params = solver.find_cube(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            print("Кубическая аппроксимация")
            print("f(x) = a0 + a1 * x + a2 * x^2 + a3 * x^3")
            print(f"Коэффициенты (a0, a1, a2, a3): {params[0]:.4f}, {params[1]:.4f}, {params[2]:.4f}, {params[3]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Кубическая"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "кубическая"
            print("")
        except Exception:
            print("")
            print("Метод кубической аппроксимации неприменим")
            print("")

        try:
            print("")
            function, params = solver.find_exp(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            print("Экспоненциальная аппроксимация")
            print("f(x) = a * e^(b * x)")
            print(f"Коэффициенты (a, b): {params[0]:.4f}, {params[1]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Экспоненциальная"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "экспоненциальная"
            print("")
        except Exception:
            print("")
            print("Метод экспоненциальной аппроксимации неприменим")
            print("")

        try:
            print("")
            function, params = solver.find_log(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            print("Логарифмическая аппроксимация")
            print("f(x) = a + b * ln(x)")
            print(f"Коэффициенты (a, b): {params[0]:.4f}, {params[1]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Логарифмическая"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "логарифмическая"
            print("")
        except Exception:
            print("")
            print("Метод логарифмической аппроксимации неприменим")
            print("")

        try:
            print("")
            function, params = solver.find_pow(x, y)
            R2, R2_msg = solver.find_R2(x, y, function)
            sko = solver.find_sko(x, y, function)
            measure_of_deviation = solver.find_measure_of_deviation(x, y, function)
            print("Степенная аппроксимация")
            print("f(x) = a * x^b")
            print(f"Коэффициенты (a, b): {params[0]:.4f}, {params[1]:.4f}")
            print(f"СКО: {sko:.4f}")
            print(f"Коэффициент детерминации: {R2:.4f}, {R2_msg}")
            print(f"Мера отклонения: {measure_of_deviation:.4f}")
            functions["Степенная"] = function
            if sko < min_sko:
                min_sko = sko
                best_func = "степенная"
            print("")
        except Exception:
            print("")
            print("Метод степенной аппроксимации неприменим")
            print("")

        print(f"Самая точная функция аппроксимации: {best_func}")
        plt.figure(figsize=(10, 6))
        plt.scatter(x, y, color='red', marker='o', s=50, label="Исходные точки", zorder=5)

        x_values = []
        n = 1000
        h = (max(x) - min(x) + 2) / n
        for i in range(n + 1):
            x_values.append(min(x) + h * i)

        for key in functions:
            function = functions[key]
            y_values = []
            for value in x_values:
                y_values.append(function(value))
            plt.plot(x_values, y_values, linewidth=2, label=key)

        plt.title("Аппроксимация функции")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.legend()
        plt.show()