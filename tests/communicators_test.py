import pytest

from preciceconfigvisualizer.cli import makeVisualizeParser, runVisualize
from preciceconfigvisualizer.common import configFileToDotCode


@pytest.mark.parametrize("version", ["v2", "v3"])
@pytest.mark.parametrize("mode", [None, "hide", "merged", "full"])
def test_communicator_visibility(version, mode, tmp_path):
    source = f"samples/{version}/solverdummy.xml"
    output = tmp_path / "graph.dot"
    options = ["--communicators", mode] if mode else []
    args = makeVisualizeParser().parse_args([source, "-o", str(output), *options])
    with args.outfile:
        assert runVisualize(args) == 0

    dot = output.read_text()
    kwargs = {"communicators": mode} if mode else {}
    assert dot == configFileToDotCode(source, **kwargs)
    assert "Coupling Schemes" in dot
    assert ("dataOne" if version == "v2" else "Data-One") in dot
    assert ("Communicators" in dot) == (mode == "full")
    assert ("m2n-" in dot) == (mode == "full")
    assert ("sockets" in dot) == (mode in ("full", "merged"))
