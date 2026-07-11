import array
import random
import time

import hello

N = 5_000_000
random.seed(0)
a = [random.random() for _ in range(N)]
b = [random.random() for _ in range(N)]


def py_dot(a, b):
    s = 0.0
    for x, y in zip(a, b):
        s += x * y
    return s


def timed(label, fn):
    t0 = time.perf_counter()
    r = fn()
    dt = time.perf_counter() - t0
    print(f"  {label:<40} {dt*1e3:8.2f} ms   result={r:.4f}")
    return dt


print(f"\ndot product of two {N:,}-element vectors\n")
t_py = timed("pure Python (boxed objects)", lambda: py_dot(a, b))
t_c = timed("C++ dot() over Python lists", lambda: hello.dot(a, b))

# array('d', ...) packs the numbers into a raw contiguous block of C doubles.
aa = array.array("d", a)
bb = array.array("d", b)
t_buf = timed("C++ dot_buffer() over raw doubles", lambda: hello.dot_buffer(aa, bb))

t_np = None
try:
    import numpy as np

    na, nb = np.asarray(a), np.asarray(b)
    t_np = timed("numpy.dot (BLAS reference)", lambda: float(np.dot(na, nb)))
except ImportError:
    pass

print("\nspeedup vs pure Python:")
print(f"  C++ over Python lists : {t_py/t_c:6.1f}x")
print(f"  C++ over raw doubles  : {t_py/t_buf:6.1f}x   <- deleting the per-element unbox")
if t_np:
    print(f"  numpy.dot (BLAS)      : {t_py/t_np:6.1f}x")
print()
