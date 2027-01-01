# -*- coding: utf-8 -*-
"""For testing neuromaps.transforms functionality."""

import nibabel as nib
import numpy as np
import pytest

from neuromaps import transforms


@pytest.mark.xfail
def test__regfusion_project():
    """Test projecting a volume to a surface."""
    assert False


@pytest.mark.xfail
def test__vol_to_surf():
    """Test projecting a volume to a surface."""
    assert False


@pytest.mark.xfail
def test_mni152_to_civet():
    """Test projecting a volume to a surface."""
    assert False


@pytest.mark.xfail
def test_mni152_to_fsaverage():
    """Test projecting a volume to a surface."""
    assert False


@pytest.mark.xfail
def test_mni152_to_fslr():
    """Test projecting a volume to a surface."""
    assert False


@pytest.mark.xfail
def test_mni152_to_mni152():
    """Test projecting a volume to a surface."""
    assert False


def test__check_hemi():
    """Test checking the hemisphere."""
    d, h = zip(*transforms._check_hemi('test', 'L'))
    assert d == ('test',) and h == ('L',)

    for d, h in (('test', None), ('test', 'invalid_hemi')):
        with pytest.raises(ValueError):
            transforms._check_hemi(d, h)


@pytest.mark.workbench
def test__surf_to_surf_keeps_labels():
    """Test that resampling a label image keeps its label table."""
    labeltable = nib.gifti.GiftiLabelTable()
    for key, name in enumerate(('???', 'V1', 'V2')):
        label = nib.gifti.GiftiLabel(key)
        label.label = name
        labeltable.labels.append(label)
    darr = nib.gifti.GiftiDataArray(np.arange(10242, dtype='int32') % 3,
                                    intent='NIFTI_INTENT_LABEL',
                                    datatype='NIFTI_TYPE_INT32')
    img = nib.GiftiImage(darrays=[darr], labeltable=labeltable)

    out, = transforms.fsaverage_to_fslr(img, '32k', hemi='L',
                                        method='nearest')

    assert out.labeltable.get_labels_as_dict() == {0: '???', 1: 'V1',
                                                   2: 'V2'}
    assert out.darrays[0].data.dtype == np.int32
    assert nib.nifti1.intent_codes.label[out.darrays[0].intent] == 'label'


@pytest.mark.xfail
def test__surf_to_surf():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_civet_to_fslr():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fslr_to_civet():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_civet_to_fsaverage():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fsaverage_to_civet():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fslr_to_fsaverage():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fsaverage_to_fslr():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_civet_to_civet():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fslr_to_fslr():
    """Test projecting a surface to another surface."""
    assert False


@pytest.mark.xfail
def test_fsaverage_to_fsaverage():
    """Test projecting a surface to another surface."""
    assert False
