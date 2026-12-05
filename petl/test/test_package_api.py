"""Regression tests for the root petl package public API surface."""

import petl
import petl.io


def test_petl_base_is_io_base():
    # Star-imports from util and io both historically leaked a ``base``
    # submodule; pin petl.base to the I/O module so fromcolumns stays reachable.
    assert petl.base is petl.io.base
    assert hasattr(petl.base, "fromcolumns")
