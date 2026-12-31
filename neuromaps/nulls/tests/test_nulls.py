# -*- coding: utf-8 -*-
"""For testing neuromaps.nulls.nulls functionality."""

import nibabel as nib
import numpy as np
import pytest
from scipy.spatial.distance import cdist

from neuromaps.nulls import burt2020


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


@pytest.mark.parametrize('parcellated', [True, False])
def test_burt2020(parcellated, capfd):
    """Test burt2020 null model and its progress messages."""
    pytest.importorskip('brainsmash')

    n_hemi, n_perm = 40, 5
    rs = np.random.default_rng(1234)
    data = rs.random(2 * n_hemi)
    coords = rs.random((2, n_hemi, 3))
    distmat = tuple(cdist(xyz, xyz) for xyz in coords)
    kwargs = dict(n_perm=n_perm, seed=1234, distmat=distmat)
    if parcellated:
        labels = np.arange(1, 2 * n_hemi + 1, dtype='int32')
        kwargs['parcellation'] = tuple(
            nib.GiftiImage(darrays=[nib.gifti.GiftiDataArray(
                hemi, intent='NIFTI_INTENT_LABEL', datatype='int32')])
            for hemi in np.split(labels, 2)
        )
    else:
        kwargs.update(ns=20, knn=20)

    quiet = burt2020(data, **kwargs)
    assert quiet.shape == (len(data), n_perm)
    assert not np.isnan(quiet).any()
    assert 'Done' not in ''.join(capfd.readouterr())

    verbose = burt2020(data, verbose=True, **kwargs)
    assert 'Done' in ''.join(capfd.readouterr())
    np.testing.assert_array_equal(verbose, quiet)


@pytest.mark.xfail
def test_moran():
    """Test moran null model."""
    assert False
