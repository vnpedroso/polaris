import click

from polaris.base.base_linter import Linter

from polaris.example.handlers.example_handler import ExampleHandler

from polaris.example.checkers.unused_variable import UnusedVarChecker

EPILOG = """
    Example:

    exp-linter run <dir>/<some_script.py>

    exp-linter run <dir>

    exp-linter run <dir>/<subdir>

    exp-linter run <dir>/<subdir> -c exp_001, exp_004
"""

@click.group()
@click.pass_context
def exp_linter(ctx: click.Context):
    """A Polaris example implementation"""

    linter          = Linter()
    linter.handler  = ExampleHandler()

    linter.checkers.add(UnusedVarChecker(offense_code="EXP_001"))

    ctx.obj         = linter


@exp_linter.command(epilog=EPILOG)
@click.pass_context
@click.argument("files", nargs=-1, type=click.Path(), help="path to a file or directory")
@click.option("-c","--checks", nargs=1, type=click.STRING, help="coma-separated list of checks")
def run(ctx: click.Context, files, checks):
    """lints file(s) for all checks or a list of checks"""

    linter = ctx.obj

    if checks:
        wanted      = {ck.strip().lower() for ck in checks.split(",")}
        available   = {ck.offense_code.lower() for ck in linter.checkers}

        if invalid := wanted - available:
            raise click.BadParameter(
                f"invalid check(s): {', '.join(invalid)}",
                param_hint="--checks"
            )

        linter.checkers = {
            ck for ck in linter.checkers if ck.offense_code.lower() in wanted
        }

        # click discards return values of its commands, exit code must set explicitly through the click.Context
        exit_code = linter.run(files)
        ctx.exit(exit_code)