"""Finite checks for target population balance and exterior support projections."""
import numpy as np
from numpy.linalg import eigvalsh, norm, svd


def coherence():
    for s in (1., .1, .01, .001):
        j = np.array([[0., 1.], [s, 1.]])
        k = j.T @ j
        sigma = np.array([[2., -s], [-s, s*s]]) / (2 + s*s)
        assert eigvalsh(sigma)[0] > 0 and abs(np.trace(sigma) - 1) < 1e-14
        assert norm(j @ sigma @ j.T - (k @ sigma + sigma @ k)/2) < 1e-14
        p, eta = np.diag(sigma)
        gain = j[0, 1]**2 * eta
        cross = k[0, 1] * sigma[1, 0]
        assert abs(p*k[0, 0] - gain + cross) < 1e-14
        assert abs(p*k[0, 0] - gain) > .99 * eta
        assert 3*p*k[0, 0] <= 4*eta*norm(k, 2)


def projections():
    rng = np.random.default_rng(42)
    n = 6
    # A coherent sum of two complex product vectors has rank at most two per cut.
    def vector():
        x = np.ones(1)
        for _ in range(n):
            x = np.kron(x, rng.normal(size=2) + 1j*rng.normal(size=2))
        return x / norm(x)

    d = vector() + vector()
    d /= norm(d)
    basis = np.arange(2**n).reshape([2]*n)
    eye = np.eye(2**n)
    kernel, restricted, gain = [], [], []
    rate, m = 0., 1.
    for i in range(n-1):
        order = np.moveaxis(basis, (i, i+1), (0, 1)).ravel()
        inverse = np.argsort(order)

        def lift(pair, outside):
            return np.kron(pair, outside)[np.ix_(inverse, inverse)]

        u, s, vh = svd(d[order].reshape(4, -1), full_matrices=False)
        assert s[1] > .01 and s[2] < 1e-13
        m = min(m, s[1]**2)
        local = u[:, :2] @ u[:, :2].conj().T
        outside = vh[:2].T @ vh[:2].conj()
        w = lift(np.eye(4), outside)
        t = lift(np.eye(4) - local, np.eye(2**(n-2)))
        assert norm(w @ d - d) + norm(t @ d) < 1e-12
        kernel.append(t @ w)
        restricted.append(t)
        j = lift(rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)),
                 np.eye(2**(n-2)))
        j -= np.vdot(d, j @ d) * eye
        j /= norm(j, 2)
        assert abs(np.vdot(d, j @ d)) < 1e-13
        assert norm(w @ j @ d - j @ d) < 1e-12
        gain.append(j.conj().T @ w @ j)
        rate += norm(j @ d)**2

    for i in range(n-1):
        for k in range(i+2, n-1):
            assert norm(kernel[i] @ kernel[k]) < 1e-12
    assert norm(sum(kernel[::2]), 2) <= 1 + 1e-12
    assert norm(sum(restricted[::2]), 2) > 2.99  # false without W
    assert norm(sum(gain), 2)**.5 <= np.sqrt(2) + np.sqrt(rate / m)


if __name__ == "__main__":
    coherence()
    projections()
    print("PASS: four stationary balances and complex six-spin exterior projections")
