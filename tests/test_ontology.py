"""Tests of the generated ontology: every join property exists with a core-class range."""

from pathlib import Path

import pytest
from rdflib import OWL, RDF, RDFS, Graph

PKG = Path(__file__).resolve().parents[1] / "townsquare_connector"

PACK = "https://knuckles-team.github.io/ontology/connector/townsquare#"
CORE = "https://knuckles-team.github.io/ontology/core#"

# (property, range) local names of the fleet joins the spec states.
JOINS = (
    ("communityGeography", "Region"),
    ("serviceRequestDataset", "Dataset"),
    ("communityDataset", "Dataset"),
    ("placeIdentity", "GeopoliticalEntity"),
    ("catalogHitIdentity", "GeopoliticalEntity"),
    ("settlementRegion", "Region"),
    ("incidentRegion", "Region"),
    ("districtIdentity", "GeopoliticalEntity"),
    ("serviceAreaRegion", "Region"),
)


# spec: CONN-TOWNSQUARE-CONNECTOR-R003
@pytest.mark.spec("CONN-TOWNSQUARE-CONNECTOR-R003")
def test_the_join_properties_exist_with_core_ranges():
    graph = Graph()
    graph.parse(PKG / "ontology" / "townsquare.ttl", format="turtle")
    types = {str(s): str(o) for s, o in graph.subject_objects(RDF.type)}
    ranges = {str(s): str(o) for s, o in graph.subject_objects(RDFS.range)}
    for name, core in JOINS:
        prop = PACK + name
        assert types.get(prop) == str(OWL.ObjectProperty), name
        assert ranges.get(prop) == CORE + core, name
