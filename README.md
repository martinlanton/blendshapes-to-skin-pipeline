# blendshapes-to-skin-pipeline

Turns facial blendshapes into a skinned rig. The pipeline ties two solver
packages together:

1. **[facial-joints-layout](https://github.com/martinlanton/facial-joints-layout)**
   optimizes the rigger's joint layout: where the joints sit and how many
   there are.
2. **[metacompskin](https://github.com/martinlanton/meta-compskin)**
   compresses the blendshapes into skinning on that layout.

The solvers live in their own packages; this one only calls them in order and
carries the tooling around them.

## Usage

```python
from blendshapes_to_skin_pipeline.heads import load_head

head = load_head("head.npz")  # alpha estimated from the head (experimental)
head = load_head("head.npz", alpha=10.0)  # or the alpha you choose
```

Without an alpha, the head gets metacompskin's estimate from its geometry. That
estimator is **experimental and validated for heads in centimetres only**; for a
head in another unit, pass the alpha.

## Install

```bash
pip install git+https://github.com/martinlanton/blendshapes-to-skin-pipeline.git
```

This installs both solver packages as well. They are not on PyPI, so pip
fetches them from their repositories (Git must be installed).

**GPU.** metacompskin runs on PyTorch, and pip installs its CPU build by
default. For a CUDA build, install PyTorch first with the command from
[pytorch.org](https://pytorch.org/get-started/locally/), then install this
package.

## Development

```bash
pip install -e ".[dev]"
pytest                                  # tests
ruff format . && ruff check .           # format and lint
mypy src/                               # type checking
```

## License

MIT; see [LICENSE](LICENSE). The solver packages carry their own licenses.
