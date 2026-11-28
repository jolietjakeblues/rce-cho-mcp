"""Tests voor semantics.py."""

from rce_cho_mcp.semantics import (
    FUNCTION_PATH_NOTE,
    MONUMENT_AARD_WARNING,
    SEMANTIC_TOPICS,
    describe_topic,
    get_known_value_uris,
    list_topics,
)


def test_list_topics_is_sorted_and_non_empty():
    topics = list_topics()
    assert len(topics) == len(SEMANTIC_TOPICS)
    keys = [t["topic"] for t in topics]
    assert keys == sorted(keys)


def test_describe_topic_known():
    data = describe_topic("legal_status")
    assert data["found"] is True
    assert data["patterns"]


def test_describe_topic_unknown():
    data = describe_topic("bestaat-niet")
    assert data["found"] is False
    assert "legal_status" in data["available_topics"]


def test_get_known_value_uris_legal_status():
    uris = get_known_value_uris("legal_status")
    assert set(uris.keys()) == {"rijksmonument", "voorbeschermd", "geen rijksmonument"}
    assert all(u.startswith("https://") for u in uris.values())


def test_get_known_value_uris_monument_aard():
    uris = get_known_value_uris("monument_aard")
    assert set(uris.keys()) == {"archeologisch", "onroerend gebouwd"}


def test_maritime_topic_exists_and_points_to_mass_tool():
    data = describe_topic("maritime")
    assert data["found"] is True
    assert "query_sparql_mass" in data["description"]


def test_monument_aard_warning_and_function_path_note_are_shared():
    # Deze module-constanten worden ook in ontology/registry.py hergebruikt
    # (zie test_ontology.py); hier alleen checken dat ze bestaan en niet leeg zijn.
    assert "GEEN fijnmazige" in MONUMENT_AARD_WARNING
    assert "heeftOorspronkelijkeFunctie" in FUNCTION_PATH_NOTE


def test_formeel_standpunt_topic_states_the_default_rule():
    data = describe_topic("formeel_standpunt")
    assert data["found"] is True
    assert "UITSLUITEND kennis met ceo:formeelStandpunt true" in data["description"]


def test_formeel_standpunt_rule_exempts_archaeology_classes():
    from rce_cho_mcp.semantics import FORMEEL_STANDPUNT_EXEMPT_CLASSES

    description = describe_topic("formeel_standpunt")["description"]
    assert "UITZONDERING ARCHEOLOGIE" in description
    for name in FORMEEL_STANDPUNT_EXEMPT_CLASSES:
        assert f"ceo:{name}" in description
    assert "GEEN betekenis" in describe_topic("archaeology")["description"]


def test_archaeology_topic_documents_archis2_period():
    data = describe_topic("archaeology")
    archis = next(p for p in data["patterns"] if "Archis2" in p["name"])
    assert "niet meer" in archis["guidance"]
    assert "registratiedatum" in archis["guidance"]


def test_gemeenten_topic_covers_herindelingen():
    data = describe_topic("gemeenten")
    assert data["found"] is True
    assert "herindeling" in data["description"]
    assert any("owms:predecessor" in p["path"] for p in data["patterns"])


def test_images_and_library_topics_point_to_their_own_tools():
    assert "query_sparql_afbeeldingen" in describe_topic("images")["description"]
    assert "query_sparql_bibliotheek" in describe_topic("library")["description"]


def test_gemeentegeschiedenis_topic_exists_and_points_to_its_tool():
    data = describe_topic("gemeentegeschiedenis")
    assert data["found"] is True
    assert "query_sparql_gemeentegeschiedenis" in data["description"]
    assert "https://w3id.org/plato#" in data["description"]
    # De taalgetagde-toponiemvalkuil is de eerste fout die een model hier maakt.
    assert any("taalgetagd" in p["guidance"] for p in data["patterns"])
    assert "gemeentegeschiedenis" in describe_topic("gemeenten")["description"]


def test_images_topic_uses_monument_node_not_cho_uri():
    """Na de hermodellering van de Beeldbank (2026-11) loopt de koppeling via
    een monumentknoop met het rijksmonumentnummer, niet via de CHO-URI."""
    patterns = {p["name"]: p for p in describe_topic("images")["patterns"]}
    fotos = patterns["Foto's bij een rijksmonument"]
    assert "sdo:identifier" in fotos["path"]
    assert 'sdo:propertyID "rijksmonumentnummer"' in fotos["guidance"]
    assert "sdo:LandmarksOrHistoricalBuildings" in fotos["guidance"]
    assert "329.420" not in fotos["guidance"]
    assert "MONUMENTKNOOP" in patterns["Identificatienummers en licentie"]["guidance"]


def test_library_topic_uses_variable_length_periodical_path():
    """De keten artikel -> tijdschrift is niet altijd drie stappen lang
    (gemeten 2026-11-24): het topic moet sdo:isPartOf+ aanraden."""
    topic = describe_topic("library")
    assert "216.866" in topic["description"]
    patterns = {p["name"]: p for p in topic["patterns"]}
    assert "sdo:isPartOf+ ?tijdschrift" in patterns["Tijdschriftartikelen"]["guidance"]
