import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

def f(x):
    return x**2

a, b = 0, 2
N = 5000  # кількість випадкових точок

x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, max(f(np.linspace(a, b, 100))), N)

under_curve = y_rand < f(x_rand)
integral_mc = (b - a) * max(y_rand) * np.mean(under_curve)

print("Інтеграл методом Монте-Карло:", integral_mc)

result, error = spi.quad(f, a, b)
print("Аналітичний інтеграл (quad):", result)
print("Похибка:", error)

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b, 100)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

ax.scatter(x_rand, y_rand, c=under_curve, cmap='coolwarm', s=10, alpha=0.5)

ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.5])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title('Метод Монте-Карло для f(x) = x^2')

plt.grid()
plt.show()

