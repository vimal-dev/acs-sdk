import logging

from acs_sdk.core.response_mapper import DefaultResponseMapper


def test_extract_returns_inner_when_envelope_present(caplog):
    mapper = DefaultResponseMapper()
    with caplog.at_level(logging.WARNING, logger="cloudstack"):
        result = mapper.extract({"listzonesresponse": {"count": 1}}, "listzonesresponse")
    assert result == {"count": 1}
    assert caplog.records == []


def test_extract_logs_when_envelope_missing(caplog):
    mapper = DefaultResponseMapper()
    response = {"updatenetworkaclresponse": {"id": "x"}, "other": {}}
    with caplog.at_level(logging.WARNING, logger="cloudstack"):
        result = mapper.extract(response, "updatenetworkaclitemresponse")
    assert result == response
    assert len(caplog.records) == 1
    message = caplog.records[0].getMessage()
    assert "updatenetworkaclitemresponse" in message
    assert "updatenetworkaclresponse" in message
    assert "other" in message


def test_extract_logs_when_response_not_dict(caplog):
    mapper = DefaultResponseMapper()
    with caplog.at_level(logging.WARNING, logger="cloudstack"):
        result = mapper.extract(["unexpected"], "listzonesresponse")
    assert result == {}
    assert "list" in caplog.records[0].getMessage()


def test_extract_uses_custom_logger(caplog):
    mapper = DefaultResponseMapper(logger=logging.getLogger("custom.mapper"))
    with caplog.at_level(logging.WARNING, logger="custom.mapper"):
        mapper.extract({"a": {}}, "b")
    assert caplog.records[0].name == "custom.mapper"
