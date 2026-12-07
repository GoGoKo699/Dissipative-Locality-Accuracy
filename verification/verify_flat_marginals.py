#!/usr/bin/env python3
"""Check the finite mixed-output witnesses and their diagonal-rate limits."""

from __future__ import annotations

import json

import numpy as np
from scipy.linalg import dft, eigvals, null_space, solve
from scipy.optimize import minimize_scalar

from verify import lindblad_matrix, reduced_state, require


def construction(dimension: int, complement: int):
    """Use the displayed Schmidt basis and one rank-one local jump."""
    total = dimension * complement
    ket = np.eye(total).reshape(dimension, complement, total)
    a = 1 / (4 * dimension**3)
    b = (1 - a) / (dimension - 1)
    s_squared = np.sqrt(b)
    c_squared = 1 - s_squared
    s, c = np.sqrt(s_squared), np.sqrt(c_squared)

    target = sum(ket[index, index] for index in range(dimension)) / np.sqrt(dimension)
    phi = np.sqrt(a) * ket[1, 1] + np.sqrt(b) * sum(
        ket[index, index] for index in range(dimension) if index != 1
    )
    x, y = ket[0, 1], ket[1, 0]
    z = (ket[0, 0] - np.sqrt(b) * phi) / np.sqrt(1 - b)
    u = c * x + s * y
    pair = c * y - s * x
    active = np.column_stack((phi, u, (pair + z) / np.sqrt(2), (pair - z) / np.sqrt(2)))

    projection = ket[1, 1] - active @ (active.T @ ket[1, 1])
    projection /= np.linalg.norm(projection)
    others = null_space(np.column_stack((active, projection)).T)
    outside = np.column_stack((projection, others)) @ dft(total - 4, scale="sqrtn")
    basis = np.column_stack((active, outside))

    local_jump = np.outer(np.eye(dimension)[0], np.eye(dimension)[1])
    jump = np.kron(local_jump, np.eye(complement))
    built = {
        "target": target,
        "basis": basis,
        "jump": jump,
        "a": a,
        "b": b,
        "s_squared": s_squared,
        "c_squared": c_squared,
    }
    return built


def trace_fixed_solution(generator, row):
    """Replace a redundant balance equation with normalization."""
    system = generator.copy()
    system[0, :] = row
    rhs = np.zeros(len(row))
    rhs[0] = 1
    return solve(system, rhs)


def flat_error_bound(dimension: int):
    def bound(delta):
        angular = 2 * np.sqrt(delta * (1 - delta))
        return delta + (1 - 2 * delta) * (1 - angular) / dimension

    result = minimize_scalar(bound, bounds=(0, 0.5), method="bounded")
    require(result.success, "Could not minimize the flat-marginal bound")
    return max(1 / (2 * dimension), min(result.fun, bound(0), bound(0.5)))


def verify_case(dimension: int, complement: int):
    built = construction(dimension, complement)
    target, basis, jump = built["target"], built["basis"], built["jump"]
    a, b, s_squared, c_squared = (built[key] for key in ("a", "b", "s_squared", "c_squared"))
    total = dimension * complement

    marginal = reduced_state(target, (dimension, complement), (0,))
    require(np.allclose(marginal, np.eye(dimension) / dimension), "Nonflat target marginal")
    require(np.max(np.abs(basis.conj().T @ basis - np.eye(total))) < 1e-12, "Bad basis")
    require(abs(np.linalg.norm(jump, 2) - 1) < 1e-12, "Jump norm changed")

    rotated_jump = basis.conj().T @ jump @ basis
    rates = np.abs(rotated_jump) ** 2
    np.fill_diagonal(rates, 0)
    require(np.max(rates[4:, :4]) < 1e-24, "Active class leaks")
    require(np.min(rates[:4, 4:].sum(axis=0)) > 0, "Outside class does not enter")
    require(min(np.min(rates[0, 1:4]), np.min(rates[1:4, 0])) > 0, "Bad active links")
    outgoing = rates.sum(axis=0)
    rate_matrix = rates - np.diag(outgoing)
    probability = trace_fixed_solution(rate_matrix, np.ones(total))
    require(np.min(probability) > -1e-12, "Negative invariant probability")
    require(np.max(np.abs(rate_matrix @ probability)) < 1e-12, "Population residual")

    ell_squared = a * b / (1 - b)
    ratio_pair = 2 * a * (1 - b * c_squared) / (b * c_squared * (1 + ell_squared))
    ratio_u = a * c_squared / s_squared + ratio_pair * ell_squared * c_squared / (2 * s_squared)
    expected_leader = 1 / (1 + ratio_pair + ratio_u)
    require(abs(probability[0] - expected_leader) < 1e-12, "Closed-form balance mismatch")
    require(abs(probability[2] + probability[3] - ratio_pair * probability[0]) < 1e-12, "Pair balance")

    spectral_decay = sorted(eigvals(rate_matrix).real, reverse=True)[1]
    require(spectral_decay < -1e-6, "No classical gap")
    target_in_basis = basis.conj().T @ target
    limiting_fidelity = float(probability @ (np.abs(target_in_basis) ** 2))
    pure_fidelity_ceiling = 1 - 1 / dimension
    require(limiting_fidelity > pure_fidelity_ceiling, "No mixed improvement")
    require(1 - limiting_fidelity >= flat_error_bound(dimension) - 1e-8, "Converse violated")

    label = np.arange(total)
    levels = label + 2 * total * label**2
    gaps = levels[:, None] - levels[None, :]
    require(np.unique(gaps[gaps != 0]).size == total * (total - 1), "Repeated level gaps")
    results = []
    for scale in (1, 10, 1000):
        generator = lindblad_matrix(np.diag(scale * levels), rotated_jump)
        trace_row = np.eye(total).ravel(order="F")
        stationary = trace_fixed_solution(generator, trace_row)
        density = stationary.reshape((total, total), order="F")
        residual = np.linalg.norm(generator @ stationary)
        require(residual < 1e-9, "Finite generator residual")
        require(np.max(np.abs(density - density.conj().T)) < 1e-10, "Non-Hermitian solution")
        require(np.min(np.linalg.eigvalsh(density)) > -1e-10, "Nonpositive solution")
        fidelity = np.vdot(target_in_basis, density @ target_in_basis).real
        require(fidelity > pure_fidelity_ceiling, "Finite generator loses mixed gain")
        spectrum = eigvals(generator)
        require(np.count_nonzero(np.abs(spectrum) < 1e-7) == 1, "Nonunique stationary mode")
        gap = -np.max(spectrum[np.abs(spectrum) >= 1e-7].real)
        require(gap > 1e-6, "Generator does not relax")
        results.append((scale, float(fidelity), float(gap), float(residual)))

    require(abs(results[-1][1] - limiting_fidelity) < 3e-7, "Finite control missed rate limit")
    return {
        "support_dimension": dimension,
        "complement_dimension": complement,
        "rate_limit_fidelity": limiting_fidelity,
        "pure_fidelity_ceiling": pure_fidelity_ceiling,
        "finite_scale_fidelity_gap_residual": results,
    }


def verify_asymptotics():
    scaled_gains = []
    for dimension in (64, 256, 1024, 4096):
        a = 1 / (4 * dimension**3)
        b = (1 - a) / (dimension - 1)
        s_squared = np.sqrt(b)
        c_squared = 1 - s_squared
        ell_squared = a * b / (1 - b)
        ratio_pair = 2 * a * (1 - b * c_squared) / (b * c_squared * (1 + ell_squared))
        ratio_u = a * c_squared / s_squared + ratio_pair * ell_squared * c_squared / (2 * s_squared)
        overlap = (np.sqrt(a) + np.sqrt((dimension - 1) * (1 - a))) ** 2 / dimension
        lower_fidelity = overlap / (1 + ratio_u + ratio_pair)
        scaled_gain = dimension**2 * (lower_fidelity - 1 + 1 / dimension)
        require(0 < scaled_gain < dimension / (dimension - 2), "Gain outside converse")
        scaled_gains.append((dimension, float(scaled_gain)))
    require(abs(scaled_gains[-1][1] - 0.5) < 0.03, "Unexpected asymptotic gain")
    return scaled_gains


def main():
    cases = [(3, 3), (3, 4), (4, 4), (5, 5)]
    results = {
        "status": "passed",
        "finite_witnesses": [verify_case(*case) for case in cases],
        "dimension_squared_times_guaranteed_gain": verify_asymptotics(),
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
