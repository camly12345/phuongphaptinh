import math
hamf = input("Nhập hàm f(x): ")  # Ví dụ: x**2 - x - 1
x0 = float(input("Nhập giá trị x0: "))
x1 = float(input("Nhập giá trị x1: "))
epsilon = float(input("Nhập sai số tuyệt đối: "))
#định nghĩa hàm f(x) từ biểu thức nhập vào
def f(x):
    return eval(hamf, {"x": x, "math": math, "__builtins__": {}})

print(f"\n{'Lần lặp':<8}{'x':<15}{'Sai số':<15}")
print(f"{0:<8}{x0:<15.10f}")
print(f"{1:<8}{x1:<15.10f}")
for i in range(100):
    fx0 = f(x0)
    fx1 = f(x1)

    if fx1 - fx0 == 0:
        print("Mẫu số bằng 0. Dừng.")
        break

    x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
    saiso = abs(x2 - x1)
    print(f"{i+2:<8}{x2:<15.10f}{saiso:<15.10f}")

    if saiso < epsilon:
        print(f"\n Nghiệm gần đúng: x = {x2:.10f}")
        break

    x0, x1 = x1, x2
else:
    print("Không hội tụ sau 100 lần lặp.")
