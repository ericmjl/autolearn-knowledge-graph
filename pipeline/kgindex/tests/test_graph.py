"""Graph interface on the Ladybug backend, with a tiny synthetic graph (no wiki needed)."""
import pytest

from kgindex.graph_ladybug import LadybugBackend

NOTES = [(i, k, i.upper(), "current", None) for i, k in [
    ("e1", "evergreen"), ("e2", "evergreen"), ("e3", "evergreen"), ("e4", "evergreen"),
    ("s1", "source-note"), ("raw-r1", "raw"), ("c1", "concept")]]
NEDGES = [("e1", "s1", "draws_on"), ("e2", "s1", "draws_on"), ("e3", "e2", "supersedes"),
          ("e4", "e3", "supersedes"), ("e1", "e2", "contradicts"), ("s1", "raw-r1", "summarizes")]
CEDGES = [("e1", "c1", "supports_concept"), ("e4", "c1", "supports_concept")]


@pytest.fixture(scope="module")
def path(tmp_path_factory):
    p = tmp_path_factory.mktemp("lb") / "ladybug"
    stats = LadybugBackend.build(NOTES, NEDGES, CEDGES, path=p)
    assert stats["notes"] == 7 and stats["edges"] == 8
    return p


def _open(path, exclude=()):
    from kgindex.graph_ladybug import _store
    return LadybugBackend(_store(path), exclude)


def test_neighbors_hops_and_concepts_not_walked(path):
    g = _open(path)
    try:
        nb = g.neighbors(["e1"], hops=2)
        assert nb["s1"] == 1 and nb["e2"] == 1 and nb["e3"] == 2
        assert "e4" not in nb          # 3 hops away over note links; only reachable via the Concept
        assert "c1" not in nb          # concepts are not a walked kind
    finally:
        g.close()


def test_exclude_hides_note_and_paths_through_it(path):
    g = _open(path, exclude=("e2",))
    try:
        nb = g.neighbors(["e1"], hops=2)
        assert "e2" not in nb and "e3" not in nb and nb["s1"] == 1
    finally:
        g.close()


def test_typed_links_chain_and_shared_sources(path):
    g = _open(path)
    try:
        assert g.typed_links("contradicts") == [("e1", "e2", "contradicts")]
        assert len(g.typed_links()) == 3
        assert g.supersede_chain("e2") == [("e3", 1), ("e4", 2)]
        assert g.shared_source_pairs() == [("e1", "e2", "s1")]
    finally:
        g.close()


def test_incremental_sync_adds_and_falls_back_on_removal(tmp_path):
    p = tmp_path / "ladybug"
    LadybugBackend.build(NOTES[:3], [("e1", "e2", "extends")], [], path=p)
    out = LadybugBackend.sync(NOTES[:4], [("e1", "e2", "extends"), ("e3", "e2", "supersedes")], [], path=p)
    assert out["mode"] == "incremental" and out["nodes_upserted"] == 1 and out["edges_added"] == 1
    assert LadybugBackend.sync(NOTES[:4], [("e1", "e2", "extends"), ("e3", "e2", "supersedes")], [], path=p)["nodes_upserted"] == 0
    g = _open(p)
    try:
        assert g.supersede_chain("e2") == [("e3", 1)]
    finally:
        g.close()
    assert LadybugBackend.sync(NOTES[:2], [], [], path=p)["mode"] == "full (removals)"
