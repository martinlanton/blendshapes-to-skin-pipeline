"""Tests for the package itself: its version and the packages it ties together."""

import importlib
import re

import pytest

import blendshapes_to_skin_pipeline


def test_package_states_a_semantic_version():
    version = blendshapes_to_skin_pipeline.__version__

    assert re.fullmatch(r"\d+\.\d+\.\d+", version)


@pytest.mark.parametrize("dependency", ["metacompskin", "facial_joints_layout"])
def test_installing_the_pipeline_installs_the_solver_packages(dependency):
    module = importlib.import_module(dependency)

    assert module.__version__
