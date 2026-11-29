from pytest import mark 

from click.testing import CliRunner

from polaris.base.base_linter import Linter
from polaris.example.example_linter import exp_linter

OFFENSE_CODE = "EXP_001"

@mark.checker
@mark.linter
@mark.example
@mark.parametrize(
    "mock_scripts",
    ["tests/example/checkers/unused_var/test_unused_var.yaml"],
    indirect=True
)
@mark.parametrize(
    "load_expected_lint_results",
    ["tests/example/checkers/unused_var/test_unused_var_expected.yaml"],
    indirect=True
)
def test_example_lint(
    mock_scripts,
    load_expected_lint_results, 
    monkeypatch,
    patch_offense_code_fmt,
    patch_severity_fmt
):

    monkeypatch.setattr(Linter, "_offense_code_fmt", patch_offense_code_fmt)
    monkeypatch.setattr(Linter, "_severity_fmt", patch_severity_fmt)

    dir_str, _      = mock_scripts
    runner          = CliRunner()

    result          = runner.invoke(exp_linter, ["run", dir_str, "-c", OFFENSE_CODE])
    stdout          = result.output

    got_output      = set(stdout.splitlines())
    want_output     = set(load_expected_lint_results.splitlines())

    got_exit_code   = result.exit_code
    want_exit_code  = 0

    assert got_output       ==  want_output
    assert got_exit_code    ==  want_exit_code