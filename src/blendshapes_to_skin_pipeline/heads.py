"""Loading a head for the pipeline: its blendshapes and the smoothing alpha."""

from dataclasses import replace
from pathlib import Path

from metacompskin.alpha_estimation import SmoothingAlphaEstimator
from metacompskin.model_data import BlendshapeModelData


def load_head(path: str | Path, alpha: float | None = None) -> BlendshapeModelData:
    """Load a head's model file, with the alpha its compression will use.

    A head the pipeline sees is usually new, so metacompskin's table of alphas
    by model name does not know it. Without an alpha, the head gets
    metacompskin's estimate from its geometry instead.

    Warning:
        The estimate is experimental and validated for heads in centimetres
        only; metacompskin raises an ``ExperimentalWarning`` saying so. For a
        head in another unit, pass the alpha.

    Args:
        path: The head's model file (``.npz``), as metacompskin reads it.
        alpha: The Laplacian smoothing weight; ``None`` estimates it.

    Returns:
        The head, its ``alpha`` set.
    """
    head = BlendshapeModelData.from_npz(str(path), alpha=alpha)
    if alpha is not None:
        return head
    return replace(head, alpha=SmoothingAlphaEstimator().estimate(head))
