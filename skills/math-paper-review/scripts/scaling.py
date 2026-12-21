from sympy import symbols, sqrt, integrate, simplify


t, T, c = symbols("t T c", positive=True)
gap = integrate(c, (t, 0, T))
integral = integrate(c**2, (t, 0, T))
norm = sqrt(integral)
rms = sqrt(integral/T)
assert simplify(gap - sqrt(T)*norm) == simplify(gap - T*rms) == 0
for duration in (1, 4):
    values = [v.subs({T: duration, c: 1}) for v in (gap, norm, rms)]
    assert values == ([1, 1, 1] if duration == 1 else [4, 2, 1])
    print(duration, values)
