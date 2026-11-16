"""Loading a head for the pipeline: its blendshapes and the smoothing alpha."""

import numpy as np
import pytest
from metacompskin.alpha_estimation import ExperimentalWarning, SmoothingAlphaEstimator
from metacompskin.model_data import BlendshapeModelData

from blendshapes_to_skin_pipeline.heads import load_head


@pytest.fixture
def head_file(tmp_path):
    """A flat 9 x 9 quad grid whose middle rises in one shape, saved as a model file."""
    side = 9
    xs, ys = np.meshgrid(np.arange(side), np.arange(side))
    rest = np.stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)], axis=1).astype(
        np.float32
    )
    index = np.arange(side**2).reshape(side, side)
    faces = np.stack(
        [index[:-1, :-1], index[:-1, 1:], index[1:, 1:], index[1:, :-1]], axis=-1
    ).reshape(-1, 4)
    deltas = np.zeros((1, side**2, 3), dtype=np.float32)
    deltas[0, :, 2] = np.exp(-((rest[:, 0] - 4) ** 2 + (rest[:, 1] - 4) ** 2) / 4)
    path = tmp_path / "head.npz"
    np.savez(
        path,
        deltas=deltas,
        rest_verts=rest,
        rest_faces=faces,
        inbetween_info=np.array({}, dtype=object),
        combination_info=np.array({}, dtype=object),
    )
    return path


def test_a_given_alpha_is_kept(head_file):
    # Act
    head = load_head(head_file, alpha=7.0)
    # Assert
    assert head.alpha == 7.0


def test_without_an_alpha_the_head_gets_the_estimate(head_file):
    # Arrange
    with pytest.warns(ExperimentalWarning):
        expected = SmoothingAlphaEstimator().estimate(
            BlendshapeModelData.from_npz(head_file)
        )
    # Act
    with pytest.warns(ExperimentalWarning):
        head = load_head(head_file)
    # Assert
    assert head.alpha == pytest.approx(expected)


def test_the_estimate_warns_that_it_is_experimental(head_file):
    # Act / Assert
    with pytest.warns(ExperimentalWarning, match="centimetres"):
        load_head(head_file)
