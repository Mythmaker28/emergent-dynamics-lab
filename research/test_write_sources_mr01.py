"""Numerical checks for the post hoc divided-difference identity."""
import numpy as np

from research.write_sources_mr01 import secant


def test_equal_close_reversed_and_zero_inputs():
    a = np.array([-2., 0., 1e-16, 1.3, 1.])
    b = np.array([-2., 0., 0., -1.3, 1.])
    for actual, expected in ((secant(a,a), 1.-np.tanh(a)**2),
                             (secant(a,b), secant(b,a)),
                             (secant(a,b)*(a-b), np.tanh(a)-np.tanh(b))):
        np.testing.assert_allclose(actual, expected, atol=1e-12, rtol=1e-10)
    assert np.isfinite(secant(a,b)).all()
