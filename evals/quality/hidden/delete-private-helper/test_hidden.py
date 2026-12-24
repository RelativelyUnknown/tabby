from pathlib import Path

from tillapp import receipt


def test_helper_is_gone_and_output_is_the_same():
    assert not hasattr(receipt, "_pad")
    assert "warn" not in Path(receipt.__file__).read_text().lower()
    assert receipt.line("Mug", 1250) == "Mug" + " " * 17 + "   12.50"
    assert receipt.line("A name longer than twenty characters", 5) == "A name longer than twenty characters" + "    0.05"
