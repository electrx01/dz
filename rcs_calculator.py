import numpy as np
from scipy.special import spherical_jn, spherical_yn


class RCSCalculator:
    def calculate_one(self, diameter, frequency):
        wavelength = 299792458 / frequency
        x = np.pi * diameter / wavelength
        n_max = int(x + 4 * x**(1 / 3) + 15)
        terms = []

        for n in range(1, n_max + 1):
            j = spherical_jn(n, x)
            j_prev = spherical_jn(n - 1, x)
            h = j + 1j * spherical_yn(n, x)
            h_prev = j_prev + 1j * spherical_yn(n - 1, x)
            a = j / h
            b = (x * j_prev - n * j) / (x * h_prev - n * h)
            terms.append((-1)**n * (n + 0.5) * (b - a))

        return wavelength**2 / np.pi * abs(sum(terms))**2

    def calculate(self, diameter, fmin, fmax):
        frequencies = np.linspace(fmin, fmax, 201)
        rcs = [self.calculate_one(diameter, f) for f in frequencies]
        return frequencies, np.array(rcs)
