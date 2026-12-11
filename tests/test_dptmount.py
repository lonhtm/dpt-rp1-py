import pytest

try:
    from dptrp1.cli.dptmount import fuse_mount_options
except (ImportError, OSError) as error:  # no FUSE bindings or no libfuse
    pytest.skip(f"dptmount needs libfuse: {error}", allow_module_level=True)


def test_big_writes_dropped_for_libfuse3():
    assert fuse_mount_options({"big_writes": True}, fuse_major_version=3) == {}


def test_big_writes_kept_for_libfuse2():
    options = {"big_writes": True}
    assert fuse_mount_options(options, fuse_major_version=2) == {"big_writes": True}
    assert options == {"big_writes": True}
