from analyzer import analyze_request


def test_detects_project_type_and_vague_terms():
    result = analyze_request("Build a MODERN WEBSITE quickly")

    assert any(item["quote"] == "WEBSITE" for item in result["confirmed"])
    assert any(item["quote"] == "MODERN" for item in result["unclear"])
    assert any(item["quote"] == "quickly" for item in result["unclear"])


def test_empty_request():
    result = analyze_request("")

    assert result["confirmed"] == []
    assert result["unclear"] == []
    assert result["missing"] == ["Project details"]