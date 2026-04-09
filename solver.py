import math

def find_linear(x, y):
    n = len(x)
    sx = sum(x)
    sxx = sum([i ** 2 for i in x])

    sy = sum(y)
    sxy = sum([x[i] * y[i] for i in range(len(x))])

    delta = det2(
        [
            [n, sx],
            [sx, sxx]
        ]
    )
    delta_1 = det2(
        [
            [sy, sx],
            [sxy, sxx]
        ]
    )
    delta_2 = det2(
        [
            [n, sy],
            [sx, sxy]
        ]
    )

    b = delta_1 / delta
    a = delta_2 / delta

    return lambda xi: a * xi + b, [a, b]


def find_quad(x, y):
    n = len(x)
    sx = sum(x)
    sxx = sum([i ** 2 for i in x])
    sxxx = sum([i ** 3 for i in x])
    sxxxx = sum([i ** 4 for i in x])

    sy = sum(y)
    sxy = sum([x[i] * y[i] for i in range(len(x))])
    sxxy = sum([x[i] ** 2 * y[i] for i in range(len(x))])

    delta = det3(
        [
            [n, sx, sxx],
            [sx, sxx, sxxx],
            [sxx, sxxx, sxxxx]
        ]
    )
    delta_0 = det3(
        [
            [sy, sx, sxx],
            [sxy, sxx, sxxx],
            [sxxy, sxxx, sxxxx]
         ]
    )
    delta_1 = det3(
        [
            [n, sy, sxx],
            [sx, sxy, sxxx],
            [sxx, sxxy, sxxxx]
         ]
    )
    delta_2 = det3(
        [
            [n, sx, sy],
            [sx, sxx, sxy],
            [sxx, sxxx, sxxy]
         ]
    )

    a0 = delta_0 / delta
    a1 = delta_1 / delta
    a2 = delta_2 / delta

    return lambda xi: a0 + a1 * xi + a2 * xi ** 2, [a0, a1, a2]


def find_cube(x, y):
    n = len(x)
    sx = sum(x)
    sxx = sum([i ** 2 for i in x])
    sxxx = sum([i ** 3 for i in x])
    sxxxx = sum([i ** 4 for i in x])
    sxxxxx = sum([i ** 5 for i in x])
    sxxxxxx =  sum([i ** 6 for i in x])

    sy = sum(y)
    sxy = sum([x[i] * y[i] for i in range(len(x))])
    sxxy = sum([x[i] ** 2 * y[i] for i in range(len(x))])
    sxxxy = sum([x[i] ** 3 * y[i] for i in range(len(x))])

    delta = det4(
        [
            [n, sx, sxx, sxxx],
            [sx, sxx, sxxx, sxxxx],
            [sxx, sxxx, sxxxx, sxxxxx],
            [sxxx, sxxxx, sxxxxx, sxxxxxx]
        ]
    )
    delta_0 = det4(
        [
            [sy, sx, sxx, sxxx],
            [sxy, sxx, sxxx, sxxxx],
            [sxxy, sxxx, sxxxx, sxxxxx],
            [sxxxy, sxxxx, sxxxxx, sxxxxxx]
        ]
    )
    delta_1 = det4(
        [
            [n, sy, sxx, sxxx],
            [sx, sxy, sxxx, sxxxx],
            [sxx, sxxy, sxxxx, sxxxxx],
            [sxxx, sxxxy, sxxxxx, sxxxxxx]
        ]
    )
    delta_2 = det4(
        [
            [n, sx, sy, sxxx],
            [sx, sxx, sxy, sxxxx],
            [sxx, sxxx, sxxy, sxxxxx],
            [sxxx, sxxxx, sxxxy, sxxxxxx]
        ]
    )
    delta_3 = det4(
        [
            [n, sx, sxx, sy],
            [sx, sxx, sxxx, sxy],
            [sxx, sxxx, sxxxx, sxxy],
            [sxxx, sxxxx, sxxxxx, sxxxy]
        ]
    )

    a0 = delta_0 / delta
    a1 = delta_1 / delta
    a2 = delta_2 / delta
    a3 = delta_3 / delta

    return lambda xi: a0 + a1 * xi + a2 * xi ** 2 + a3 * xi ** 3, [a0, a1, a2, a3]

def find_exp(x, y):
    Y = [math.log(yi) for yi in y]
    _, ab = find_linear(x, Y)
    a = math.exp(ab[1])
    b = ab[0]

    return lambda xi: a * math.exp(b * xi), [a, b]


def find_log(x, y):
    X = [math.log(xi) for xi in x]
    _, ab = find_linear(X, y)
    a = ab[1]
    b = ab[0]

    return lambda xi: a + b * math.log(xi), [a, b]


def find_pow(x, y):
    X = [math.log(xi) for xi in x]
    Y = [math.log(yi) for yi in y]
    _, ab = find_linear(X, Y)
    a = math.exp(ab[1])
    b = ab[0]

    return lambda xi: a * xi ** b, [a, b]

def find_sko(x, y, func):
    phi = [func(xi) for xi in x]
    n = len(x)

    return (sum([(y[i] - phi[i]) ** 2 for i in range(n)]) / n) ** 0.5

def find_measure_of_deviation(x, y, func):
    phi = [func(xi) for xi in x]
    n = len(x)

    return sum([(phi[i] - y[i]) ** 2 for i in range(n)])


def find_R2(x, y, func):
    phi = [func(xi) for xi in x]
    n = len(x)
    y_bar = sum(y) / n
    R2 = 1 - sum([(y[i] - phi[i]) ** 2 for i in range(n)]) / sum([(y[i] - y_bar) ** 2 for i in range(n)])
    if R2 < 0.5:
        msg = "точность недостаточна"
    elif R2 < 0.75:
        msg = "слабая аппроксимация"
    elif R2 < 0.95:
        msg = "удовлетворительная аппроксимация"
    else:
        msg = "высокая точность аппроксимации"

    return R2, msg


def find_r(x, y):
    n = len(x)
    x_bar = sum(x) / n
    y_bar = sum(y) / n
    r = sum([(x[i] - x_bar) * (y[i] - y_bar) for i in range(n)]) / (sum([(x[i] - x_bar) ** 2 for i in range(n)]) * sum([(y[i] - y_bar) ** 2 for i in range(n)])) ** 0.5
    if r == 1 or r == -1:
        msg = "строгая линейная зависимость"
    elif r == 0:
        msg = "связь отсутствует"
    elif abs(r) < 0.3:
        msg = "слабая связь"
    elif abs(r) < 0.5:
        msg = "умеренная связь"
    elif abs(r) < 0.7:
        msg = "заметная связь"
    elif abs(r) < 0.9:
        msg = "высокая связь"
    else:
        msg = "весьма высокая связь"

    return r, msg


def det2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def det3(matrix):
    return (
    matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
    - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
    + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    )


def det4(matrix):
    return (
    matrix[0][0] * det3([[matrix[1][1], matrix[1][2], matrix[1][3]],
                         [matrix[2][1], matrix[2][2], matrix[2][3]],
                         [matrix[3][1], matrix[3][2], matrix[3][3]]])
    + matrix[0][1] * -1 * det3([[matrix[1][0], matrix[1][2], matrix[1][3]],
                                [matrix[2][0], matrix[2][2], matrix[2][3]],
                                [matrix[3][0], matrix[3][2], matrix[3][3]]])
    + matrix[0][2] * det3([[matrix[1][0], matrix[1][1], matrix[1][3]],
                                [matrix[2][0], matrix[2][1], matrix[2][3]],
                                [matrix[3][0], matrix[3][1], matrix[3][3]]])
    + matrix[0][3] * -1 * det3([[matrix[1][0], matrix[1][1], matrix[1][2]],
                                [matrix[2][0], matrix[2][1], matrix[2][2]],
                                [matrix[3][0], matrix[3][1], matrix[3][2]]])
    )