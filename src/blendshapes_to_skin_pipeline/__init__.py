"""Turns facial blendshapes into a skinned rig.

The pipeline ties the solver packages together: it optimizes the rigger's
joint layout with ``facial_joints_layout``, then compresses the blendshapes
into skinning on that layout with ``metacompskin``. The solvers themselves
live in those packages; this one only calls them in order.
"""

__version__ = "0.7.0"

__all__ = ["__version__"]
