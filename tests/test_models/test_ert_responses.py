from datetime import datetime
from typing import Any

import pytest
from pydantic import BaseModel, ValidationError

from fmu.datamodels.standard_results.ert_responses_rft import ErtResponsesRftResultRow
from fmu.datamodels.standard_results.ert_responses_summary import (
    ErtResponsesSummaryResultRow,
)


@pytest.mark.parametrize(
    ("row_model", "row"),
    [
        (
            ErtResponsesRftResultRow,
            {
                "realization": 1,
                "response_key": "PRESSURE:OP_1",
                "response_value": 1.0,
                "well_connection_cell": [1, 2, 3],
            },
        ),
        (
            ErtResponsesSummaryResultRow,
            {
                "realization": 1,
                "response_key": "WOPR:OP_1",
                "time": "2026-01-01T00:00:00",
                "response_value": 1.0,
            },
        ),
    ],
)
def test_required_id_on_response_rows(
    row_model: type[BaseModel], row: dict[str, Any]
) -> None:
    with pytest.raises(ValidationError, match="observation_id"):
        row_model.model_validate(row)

    observation_id = "abcd1234"
    result = row_model.model_validate(
        {**row, "observation_id": observation_id}
    ).model_dump()
    assert result["observation_id"] == observation_id
    assert "id" not in result

    with pytest.raises(ValidationError, match="observation_id"):
        row_model.model_validate({**row, "observation_id": ""})


@pytest.mark.parametrize(
    ("row_model", "row"),
    [
        (
            ErtResponsesRftResultRow,
            {
                "realization": 1,
                "response_key": "PRESSURE:OP_1",
                "response_value": 1.0,
                "observation_id": "abcd1234",
                "well_connection_cell": [1, 2, 3],
            },
        ),
        (
            ErtResponsesSummaryResultRow,
            {
                "realization": 1,
                "response_key": "WOPR:OP_1",
                "time": "2026-01-01T00:00:00",
                "response_value": 1.0,
                "observation_id": "abcd1234",
            },
        ),
    ],
)
def test_response_error_field(row_model: type[BaseModel], row: dict[str, Any]) -> None:
    without_error = row_model.model_validate(row).model_dump()
    assert without_error["error"] is None
    assert "is_active" not in without_error

    for error in ("invalid_zone", "not_in_grid", "no_response"):
        with_error = row_model.model_validate({**row, "error": error}).model_dump(
            mode="json"
        )
        assert with_error["error"] == error

    for invalid_error in ("QC failed", 123):
        with pytest.raises(ValidationError, match="error"):
            row_model.model_validate({**row, "error": invalid_error})


def test_summary_response_requires_and_preserves_time() -> None:
    row = {
        "realization": 1,
        "response_key": "WOPR:OP_1",
        "response_value": 1.0,
        "observation_id": "abcd1234",
        "time": "2026-01-01T00:00:00",
    }

    assert ErtResponsesSummaryResultRow.model_validate(row).time == datetime(2026, 1, 1)
    with pytest.raises(ValidationError, match="time"):
        ErtResponsesSummaryResultRow.model_validate(
            {key: value for key, value in row.items() if key != "time"}
        )


@pytest.mark.parametrize("cell", [[], [1, 2], [1, 2, 3, 4]])
def test_rft_response_rejects_malformed_grid_coordinates(
    cell: list[int],
) -> None:
    with pytest.raises(ValidationError, match="well_connection_cell"):
        ErtResponsesRftResultRow.model_validate(
            {
                "realization": 1,
                "response_key": "PRESSURE:OP_1",
                "response_value": 1.0,
                "observation_id": "abcd1234",
                "well_connection_cell": cell,
            }
        )
