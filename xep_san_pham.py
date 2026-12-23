"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [
        ["DMX104", "Nồi cơm điện", 1290],
        ["DMX101", "Quạt đứng", 690],
        ["DMX107", "Máy xay sinh tố", 890],
        ["DMX102", "Bàn ủi hơi nước", 690],
        ["DMX110", "Lò vi sóng", 2190],
    ]


def _key(product):
    """Khóa sắp xếp: giá tăng dần, cùng giá thì mã tăng dần."""
    return (product[2], product[0])


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã đã chuẩn hóa."""
    clean_code = str(code).strip().upper()
    if len(clean_code) != 6 or not clean_code.startswith("DMX") or not clean_code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for item in products:
        if item[0].upper() == clean_code:
            raise ValueError(f"Mã đã có: {clean_code}")

    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_str = str(price_text).strip()
    try:
        price = int(price_str)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([clean_code, clean_name, price])
    return clean_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = [item[:] for item in products]
    n = len(result)
    comparisons = 0

    if n <= 1:
        return result, 0

    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if _key(result[j]) < _key(result[min_idx]):
                    min_idx = j
            if min_idx != i:
                result[i], result[min_idx] = result[min_idx], result[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(0, n - 1 - i):
                comparisons += 1
                if _key(result[j + 1]) < _key(result[j]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break

    elif algorithm == "insertion":
        for i in range(1, n):
            current = result[i]
            current_key = _key(current)
            j = i - 1
            while j >= 0:
                comparisons += 1
                if current_key < _key(result[j]):
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break
            result[j + 1] = current

    return result, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên."""
    rng = random.Random(5)
    rows = []
    for n in sizes:
        data = [[f"DMX{i:04d}", f"SP {i}", rng.randint(10, 100000)] for i in range(n)]
        times = []
        for alg in ALGORITHMS:
            elapsed_sec = timeit.timeit(lambda a=alg, d=data: sort_products(d, a), number=1)
            times.append(round(elapsed_sec * 1000, 1))
        rows.append((n, times[0], times[1], times[2]))
    return rows