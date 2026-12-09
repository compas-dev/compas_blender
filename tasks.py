import sys

from invoke import task


def run_python(ctx, arguments):
    ctx.run(f'"{sys.executable}" {arguments}')


@task
def test(ctx):
    """Run behavior tests."""
    run_python(ctx, "-m pytest")


@task
def lint(ctx):
    """Check maintained tooling and tests."""
    run_python(ctx, "-m ruff check .")
    run_python(ctx, "-m ruff format --check .")
    run_python(ctx, "-m compileall -q src")


@task(name="format")
def format_code(ctx):
    """Format maintained tooling and tests."""
    run_python(ctx, "-m ruff check --fix .")
    run_python(ctx, "-m ruff format .")


@task
def build(ctx):
    """Build and verify both distribution formats."""
    run_python(ctx, "-m build")
    run_python(ctx, "scripts/verify_distribution.py")
    run_python(ctx, "-m twine check dist/*")


@task(
    help={
        "blender": "Path to the Blender executable (defaults to $BLENDER, then PATH).",
        "compas": "The compas to bundle: a local checkout, a wheel, a URL or a requirement specifier (defaults to PyPI).",
        "from_pypi": "Bundle the released compas_blender wheel from PyPI instead of building it from this checkout.",
    }
)
def build_blender_extension(ctx, blender=None, compas=None, from_pypi=False):
    """Build the COMPAS Blender extension packages into dist/blender."""
    arguments = "extensions/blender/build.py"
    if blender:
        arguments += f' --blender "{blender}"'
    if compas:
        arguments += f' --compas "{compas}"'
    if from_pypi:
        arguments += " --from-pypi"
    run_python(ctx, arguments)


@task
def docs(ctx):
    """Build standalone documentation."""
    run_python(ctx, "-m mkdocs build --strict")
