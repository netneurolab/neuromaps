# -*- coding: utf-8 -*-
"""For testing neuromaps.nulls.nulls functionality."""

from types import SimpleNamespace

import numpy as np
import pytest
from joblib import Parallel, delayed

from neuromaps.nulls import nulls


@pytest.mark.xfail
def test_alexander_bloch():
    """Test alexander-bloch null model."""
    assert False


@pytest.mark.xfail
def test_vasa():
    """Test vasa null model."""
    assert False


@pytest.mark.xfail
def test_hungarian():
    """Test hungarian null model."""
    assert False


@pytest.mark.xfail
def test_baum():
    """Test baum null model."""
    assert False


@pytest.mark.xfail
def test_cornblath():
    """Test cornblath null model."""
    assert False


@pytest.mark.xfail
def test__get_distmat():
    """Test getting distance matrix."""
    assert False


@pytest.mark.xfail
def test__make_surrogates():
    """Test making surrogates."""
    assert False


@pytest.mark.xfail
def test_burt2018():
    """Test burt2018 null model."""
    assert False


@pytest.mark.parametrize('parcellation', [None, 'example-parcellation'])
def test_burt2020_verbose(monkeypatch, capsys, parcellation):
    """Both BrainSMASH generation paths report progress without changing maps."""
    maps = np.arange(6.0)
    distances = np.abs(maps[:, None] - maps)

    class Generator:
        def __init__(self, data, *args, seed, **kwargs):
            self.data = data
            self.seed = seed

        def __call__(self, n, batch_size=None):
            return np.asarray(Parallel(1)(
                delayed(np.roll)(self.data, self.seed + index)
                for index in range(n)
            ))

    def surrogates(*args, **kwargs):
        yield maps, distances, None, slice(None)

    monkeypatch.setattr(nulls, '_brainsmash_avail', True)
    monkeypatch.setattr(
        nulls, 'brainsmash', SimpleNamespace(__version__='0.11.0'), raising=False
    )
    monkeypatch.setattr(nulls, 'Base', Generator, raising=False)
    monkeypatch.setattr(nulls, 'Sampled', Generator, raising=False)
    monkeypatch.setattr(nulls, '_vol_surrogates', surrogates)

    kwargs = dict(atlas='MNI152', n_perm=3, seed=2, parcellation=parcellation)
    quiet = nulls.burt2020(maps, verbose=False, **kwargs)
    captured = capsys.readouterr()
    assert not captured.out and not captured.err
    verbose = nulls.burt2020(maps, verbose=True, **kwargs)
    captured = capsys.readouterr()
    assert '3 out of' in captured.out + captured.err
    np.testing.assert_array_equal(quiet, verbose)


@pytest.mark.xfail
def test_moran():
    """Test moran null model."""
    assert False
