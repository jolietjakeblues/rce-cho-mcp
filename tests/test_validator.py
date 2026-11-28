"""Tests voor validator.py: elke _find_*-detector apart, plus validate_sparql()."""

from rce_cho_mcp.validator import has_blocking_errors, validate_sparql


def test_valid_simple_query_has_no_errors():
    q = (
        "SELECT DISTINCT ?x WHERE { "
        "GRAPH <https://linkeddata.cultureelerfgoed.nl/graph/instanties-rce> "
        "{ ?x a <https://example.org/C> } }"
    )
    result = validate_sparql(q)
    assert result["valid"] is True


def test_missing_select_is_error():
    result = validate_sparql("WHERE { ?s ?p ?o }")
    assert result["valid"] is False
    assert any("SELECT" in e for e in result["errors"])


def test_missing_where_is_error():
    result = validate_sparql("SELECT ?s")
    assert result["valid"] is False
    assert any("WHERE" in e for e in result["errors"])


def test_ask_query_is_not_rejected_for_missing_select():
    # Regressie: de validator eiste altijd "SELECT", ook voor een geldige
    # ASK-query -- die query_sparql() expliciet ondersteunt.
    result = validate_sparql("ASK WHERE { ?s ?p ?o }")
    assert result["valid"] is True
    assert not any("SELECT ontbreekt" in e for e in result["errors"])


def test_ask_query_without_where_still_requires_where():
    # Dit fixt alleen de SELECT-eis voor ASK; de WHERE-eis blijft bewust
    # ongewijzigd (niet gerapporteerd, geen scope van deze fix).
    result = validate_sparql("ASK ?s ?p ?o")
    assert result["valid"] is False
    assert any("WHERE" in e for e in result["errors"])


def test_from_before_select_is_error():
    q = "FROM <https://x> SELECT ?s WHERE { ?s ?p ?o }"
    result = validate_sparql(q)
    assert result["valid"] is False


def test_count_without_alias_is_error():
    q = "SELECT COUNT(?s) WHERE { ?s ?p ?o }"
    result = validate_sparql(q)
    assert result["valid"] is False
    assert any("alias" in e.lower() for e in result["errors"])


def test_count_without_alias_across_multiple_lines_is_error():
    # Regressie: een kale "SELECT COUNT(" in q_upper-substringcheck miste
    # dezelfde fout zodra ze over meerdere regels of met dubbele spatie
    # geschreven was.
    q = "SELECT\n  COUNT(?s)\nWHERE { ?s ?p ?o }"
    result = validate_sparql(q)
    assert result["valid"] is False
    assert any("alias" in e.lower() for e in result["errors"])


def test_count_with_double_space_is_error():
    q = "SELECT  COUNT(?s) WHERE { ?s ?p ?o }"
    result = validate_sparql(q)
    assert result["valid"] is False
    assert any("alias" in e.lower() for e in result["errors"])


def test_language_tagged_label_filter_warning():
    q = 'SELECT ?naam WHERE { ?rm skos:prefLabel ?naam . FILTER(?naam = "Zwolle") }'
    result = validate_sparql(q)
    assert any("skos:prefLabel" in w and "STR()" in w for w in result["warnings"])


def test_language_tagged_label_filter_with_str_is_safe():
    q = 'SELECT ?naam WHERE { ?rm skos:prefLabel ?naam . FILTER(STR(?naam) = "Zwolle") }'
    result = validate_sparql(q)
    assert not any("zonder STR()" in w for w in result["warnings"])


def test_order_by_optional_warning():
    q = "SELECT ?rm WHERE { ?rm a ?c . OPTIONAL { ?rm ?p ?o } } ORDER BY ?rm"
    result = validate_sparql(q)
    assert any("tweetraps-subquery" in w for w in result["warnings"])


def test_order_by_without_optional_is_safe():
    q = "SELECT ?rm WHERE { ?rm a ?c } ORDER BY ?rm"
    result = validate_sparql(q)
    assert not any("tweetraps-subquery" in w for w in result["warnings"])


def test_cartesian_product_warning_on_two_optionals():
    q = "SELECT ?rm WHERE { ?rm a ?c . OPTIONAL { ?rm ?p1 ?o1 } OPTIONAL { ?rm ?p2 ?o2 } }"
    result = validate_sparql(q)
    assert any("cartesisch product" in w for w in result["warnings"])


def test_single_optional_is_safe():
    q = "SELECT ?rm WHERE { ?rm a ?c . OPTIONAL { ?rm ?p1 ?o1 } }"
    result = validate_sparql(q)
    assert not any("cartesisch product" in w for w in result["warnings"])


def test_untyped_numeric_literal_warning():
    q = "SELECT ?rm WHERE { ?rm ceo:huisnummer 19 }"
    result = validate_sparql(q)
    assert any("huisnummer" in w and "aanhalingstekens" in w for w in result["warnings"])


def test_quoted_numeric_literal_is_safe():
    q = 'SELECT ?rm WHERE { ?rm ceo:huisnummer "19" }'
    result = validate_sparql(q)
    assert not any("huisnummer" in w for w in result["warnings"])


def test_geosparql_timeout_warning():
    q = "SELECT ?rm WHERE { ?rm geof:sfWithin ?gebied }"
    result = validate_sparql(q)
    assert any("Shapely" in w for w in result["warnings"])


def test_large_wkt_without_limit_warning():
    q = "SELECT ?rm ?wkt WHERE { ?rm geo:asWKT ?wkt }"
    result = validate_sparql(q)
    assert any("geo:asWKT" in w for w in result["warnings"])


def test_large_wkt_with_safe_limit_is_safe():
    q = "SELECT ?rm ?wkt WHERE { ?rm geo:asWKT ?wkt } LIMIT 20"
    result = validate_sparql(q)
    assert not any("geo:asWKT" in w for w in result["warnings"])


def test_groupby_overflow_warning():
    q = "SELECT ?rm ?oms WHERE { ?rm ceo:omschrijving ?oms } GROUP BY ?oms"
    result = validate_sparql(q)
    assert any("GROUP BY" in w for w in result["warnings"])


def test_monument_uri_concat_risk_detected():
    q = (
        "SELECT ?rm WHERE { "
        'BIND(URI(CONCAT("https://linkeddata.cultureelerfgoed.nl/cho-kennis/id/rijksmonument/", '
        "?rijksmonumentnummer)) AS ?rm) }"
    )
    result = validate_sparql(q)
    assert any("cultuurhistorischObjectnummer" in w for w in result["warnings"])


def test_monument_uri_concat_to_public_register_is_safe():
    q = (
        "SELECT ?link WHERE { "
        'BIND(URI(CONCAT("https://monumentenregister.cultureelerfgoed.nl/monumenten/", '
        "?rijksmonumentnummer)) AS ?link) }"
    )
    result = validate_sparql(q)
    assert not any("CONCAT bouwt een URI-pad" in w for w in result["warnings"])


def test_monument_uri_concat_to_public_register_rijksmonument_path_is_safe():
    # Dezelfde whitelist, maar nu met een pad dat wel "rijksmonument/" bevat
    # (en dus daadwerkelijk MONUMENT_URI_CONCAT_PATTERN matcht) -- de vorige
    # test raakte dat patroon per ongeluk niet, omdat "monumenten/" geen
    # substring "rijksmonument" bevat.
    q = (
        "SELECT ?link WHERE { "
        'BIND(URI(CONCAT("https://monumentenregister.cultureelerfgoed.nl/rijksmonument/", '
        "?rijksmonumentnummer)) AS ?link) }"
    )
    result = validate_sparql(q)
    assert not any("CONCAT bouwt een URI-pad" in w for w in result["warnings"])


def test_monument_uri_concat_subdomain_suffix_bypass_is_detected():
    # Regressie: SAFE_REGISTER_DOMAIN was een kale substring-check, dus
    # "monumentenregister.cultureelerfgoed.nl.evil.com" (bevat de substring,
    # maar is een ander domein) werd eerder onterecht als veilig aangemerkt.
    q = (
        "SELECT ?link WHERE { "
        'BIND(URI(CONCAT("https://monumentenregister.cultureelerfgoed.nl.evil.com/rijksmonument/", '
        "?rijksmonumentnummer)) AS ?link) }"
    )
    result = validate_sparql(q)
    assert any("CONCAT bouwt een URI-pad" in w for w in result["warnings"])


def test_monument_uri_concat_domain_in_path_bypass_is_detected():
    q = (
        "SELECT ?link WHERE { "
        'BIND(URI(CONCAT("https://evil.com/monumentenregister.cultureelerfgoed.nl/rijksmonument/", '
        "?rijksmonumentnummer)) AS ?link) }"
    )
    result = validate_sparql(q)
    assert any("CONCAT bouwt een URI-pad" in w for w in result["warnings"])


def test_forbidden_prefix_warning():
    result = validate_sparql("SELECT ?x WHERE { ?x ceosp:iets ?y }")
    assert any("ceosp:" in w for w in result["warnings"])


def test_has_blocking_errors_true_for_invalid():
    assert has_blocking_errors("WHERE { ?s ?p ?o }") is True


def test_has_blocking_errors_false_for_valid():
    assert has_blocking_errors("SELECT ?s WHERE { ?s ?p ?o }") is False


def test_mixed_knowledge_path_without_formeel_standpunt_warns():
    q = (
        "SELECT DISTINCT ?t WHERE { GRAPH <g> { "
        "?cho ceo:heeftOmschrijving ?k . ?k ceo:omschrijving ?t } } LIMIT 5"
    )
    warnings = validate_sparql(q)["warnings"]
    assert any("formeelStandpunt" in w and "ceo:heeftOmschrijving" in w for w in warnings)


def test_mixed_knowledge_path_with_formeel_standpunt_does_not_warn():
    q = (
        "SELECT DISTINCT ?t WHERE { GRAPH <g> { "
        "?cho ceo:heeftOmschrijving ?k . ?k ceo:formeelStandpunt true ; "
        "ceo:omschrijving ?t } } LIMIT 5"
    )
    assert not any("formeelStandpunt" in w for w in validate_sparql(q)["warnings"])


def test_archaeology_class_suppresses_formeel_standpunt_warning():
    # Bij de archeologische classes heeft de boolean geen betekenis (RCE,
    # 2026-11-17): daar hoort juist niet gefilterd te worden.
    q = (
        "SELECT DISTINCT ?t WHERE { GRAPH <g> { ?v a ceo:Vondstlocatie ; "
        "ceo:heeftOmschrijving ?k . ?k ceo:omschrijving ?t } } LIMIT 5"
    )
    assert not any("formeelStandpunt" in w for w in validate_sparql(q)["warnings"])


def test_always_formal_paths_do_not_trigger_formeel_standpunt_warning():
    # heeftNaam en de functiepaden zijn in de data 100% formeelStandpunt true;
    # een waarschuwing daar zou alleen ruis zijn.
    q = (
        "SELECT DISTINCT ?n WHERE { GRAPH <g> { ?cho ceo:heeftNaam ?k . "
        "?k ceo:naam ?n . ?cho ceo:heeftOorspronkelijkeFunctie ?f } } LIMIT 5"
    )
    assert not any("formeelStandpunt" in w for w in validate_sparql(q)["warnings"])


_PHOTOS_GRAPH = "https://linkeddata.cultureelerfgoed.nl/rce/afbeeldingen/graphs/photos"
_CHO_RM = "https://linkeddata.cultureelerfgoed.nl/cho-kennis/id/rijksmonument/41069"
_IMAGES_WARNING = "sdo:about heeft een cho-kennis-URI als object"


def test_images_about_cho_uri_is_detected():
    # Sinds de hermodellering van de Beeldbank (2026-11) geeft dit patroon
    # stil nul resultaten.
    q = (
        f"SELECT ?foto WHERE {{ GRAPH <{_PHOTOS_GRAPH}> {{ "
        f"?foto a sdo:Photograph ; sdo:about <{_CHO_RM}> }} }} LIMIT 50"
    )
    result = validate_sparql(q)
    assert any(_IMAGES_WARNING in w for w in result["warnings"])


def test_images_about_cho_uri_via_values_is_detected():
    q = (
        f"SELECT ?foto WHERE {{ VALUES ?m {{ <{_CHO_RM}> }} GRAPH <{_PHOTOS_GRAPH}> {{ "
        "?foto a sdo:Photograph ; sdo:about ?m } } LIMIT 50"
    )
    result = validate_sparql(q)
    assert any(_IMAGES_WARNING in w for w in result["warnings"])


def test_images_about_monument_node_by_number_is_safe():
    q = (
        f"SELECT ?foto WHERE {{ GRAPH <{_PHOTOS_GRAPH}> {{ "
        '?id sdo:propertyID "rijksmonumentnummer" ; sdo:value "36789" . '
        "?monument sdo:identifier ?id . "
        "?foto a sdo:Photograph ; sdo:about ?monument } } LIMIT 50"
    )
    result = validate_sparql(q)
    assert not any(_IMAGES_WARNING in w for w in result["warnings"])


def test_library_about_cho_uri_is_detected():
    q = (
        "SELECT ?boek WHERE { GRAPH "
        "<https://linkeddata.cultureelerfgoed.nl/rce/bibliotheek/graphs/books> { "
        f"?boek a sdo:Book ; sdo:about <{_CHO_RM}> }} }} LIMIT 50"
    )
    result = validate_sparql(q)
    assert any(_IMAGES_WARNING in w for w in result["warnings"])
