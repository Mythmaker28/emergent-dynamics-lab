"""Independent first-step scalar prediction after complete C1c memory erasure."""
import math

import numpy as np


def first_step(engine, state):
    """Return post-step concentrations, uptake and mean uptake on the living set.

    Valid only for a globally blank memory and unit gains. No current control
    labels, simulator methods or arrays from the observed step are used.
    """
    sp, mp = engine.spec, engine.mem
    if np.any(state.Mf) or mp.k_exp != 1. or mp.k_up != 1.:
        raise ValueError("global erasure and unit experience/uptake gains required")
    rho, c, U, V, N = (x.tolist() for x in (state.rho, state.c, state.U, state.V, state.N))
    n = sp.size
    uptake = np.zeros((n, n))
    live = []
    eps = 1e-12
    for y in range(n):
        for x in range(n):
            # Orient all four faces out of this cell. Chemotaxis and advected
            # internal quantities need not use the same donor.
            r = rho[y][x]
            dr = dU = dV = 0.
            for j, i in (((y-1) % n, x), ((y+1) % n, x),
                         (y, (x-1) % n), (y, (x+1) % n)):
                other = rho[j][i]
                gradient = c[j][i] - c[y][x]
                source, sink = (r, other) if gradient > 0 else (other, r)
                attenuation = 1 + ((c[j][i] + c[y][x]) / (2 * sp.c_sat))**2
                flux = (sp.chi0 * gradient * source * max(0., 1 - sink / sp.rho_max)
                        / attenuation + sp.D_rho * (r - other))
                a, b = (y, x) if flux > 0 else (j, i)
                weight = flux / max(eps, rho[a][b])
                dr -= flux
                dU -= weight * U[a][b]
                dV -= weight * V[a][b]

            mass = r + sp.dt * dr
            u = (U[y][x] + sp.dt * dU) / max(mass, eps)
            v = (V[y][x] + sp.dt * dV) / max(mass, eps)
            sigma = (u - v) / (u + v + eps)
            # Blank memory stays blank through transport, growth and removal.
            g = (sp.dt * sp.g0 * mass * N[y][x] * max(0., 1 - mass / sp.rho_max)
                 * (1 + sp.beta * sigma))
            uptake[y, x] = min(max(g, 0.), max(N[y][x], 0.))
            if (mass + uptake[y, x]) * (1 - sp.dt * sp.k) > 1e-4:
                live.append((y, x))

    avg = math.fsum(uptake[p] for p in live) / len(live) if live else 0.
    memory = np.zeros((2, n, n))
    for y, x in live:
        # Consumption cancels the local term in uptake surprise. Only the
        # shared mean survives, apart from the role of g in the living set.
        z = N[y][x] - c[y][x] - avg
        memory[:, y, x] = min(1., max(-1., sp.dt * mp.eta_w * math.tanh(z)))
    return memory, uptake, avg
