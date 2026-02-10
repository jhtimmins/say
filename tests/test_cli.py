from click.testing import CliRunner

from say.cli import main


def test_echoes_input() -> None:
    runner = CliRunner()
    result = runner.invoke(main, input="hello\n")
    assert "hello" in result.output
