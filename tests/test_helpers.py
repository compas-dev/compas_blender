import pytest

import compas_blender


def test_default_and_explicit_blender_versions():
    assert compas_blender._check_blender_version(None) == "4.2"
    assert compas_blender._check_blender_version("3.6") == "3.6"


def test_unsupported_blender_version():
    with pytest.raises(Exception, match="Unsupported Blender version"):
        compas_blender._check_blender_version("unsupported")


def test_missing_bootstrapper(tmp_path):
    assert compas_blender._get_bootstrapper_data(str(tmp_path / "missing.py")) == {}


def test_read_bootstrapper(tmp_path):
    bootstrapper = tmp_path / "compas_bootstrapper.py"
    bootstrapper.write_text('ENVIRONMENT_NAME = "example"\n')
    assert compas_blender._get_bootstrapper_data(str(bootstrapper))["ENVIRONMENT_NAME"] == "example"


def test_installer_links_do_not_remove_target(tmp_path):
    from compas_blender._filesystem import create_symlinks
    from compas_blender._filesystem import remove_symlinks

    source = tmp_path / "source"
    source.mkdir()
    (source / "keep.txt").write_text("keep")
    link = tmp_path / "link"
    assert create_symlinks([(source, link)]) == [True]
    assert remove_symlinks([link]) == [True]
    assert (source / "keep.txt").read_text() == "keep"
    assert remove_symlinks([source]) == [False]
