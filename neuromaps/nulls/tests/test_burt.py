# -*- coding: utf-8 -*-
"""For testing neuromaps.nulls.burt functionality."""

import numpy as np
import pytest

from neuromaps.nulls import burt


def test__make_weight_matrix():
    """Test making a weight matrix."""
    rng = np.random.default_rng(0)
    x0 = rng.random((100, 100))
    x0 = 0.5 * (x0 + x0.T)
    out = burt._make_weight_matrix(x0, 0.5)
    assert out.shape == x0.shape
    assert np.allclose(np.diag(out), 0)
    assert np.allclose(out.sum(axis=1), 1.0)
    # Non-uniform spacing where row sums differ across nodes
    pts = np.array([[0.0], [1.0], [2.0], [10.0], [11.0]])
    dist = np.abs(pts - pts.T)
    w = burt._make_weight_matrix(dist, 2.0)
    assert np.allclose(np.diag(w), 0)
    assert np.allclose(w.sum(axis=1), 1.0)


@pytest.mark.xfail
def test_estimate_rho_d0():
    """Test estimating rho and d0."""
    assert False


@pytest.mark.xfail
def test_make_surrogate():
    """Test making a surrogate."""
    assert False


@pytest.mark.xfail
def test_batch_surrogates():
    """Test batching surrogates."""
    assert False
