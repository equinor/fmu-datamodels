from typing import Any

import pytest
from pydantic import TypeAdapter, ValidationError

from fmu.datamodels.fmu_results import data
from fmu.datamodels.fmu_results.enums import FMUContext, IdentifyingAttribute
from fmu.datamodels.fmu_results.fmu_results import FmuResults
from fmu.datamodels.fmu_results.standard_result import (
    AnyStandardResult,
    FluidContactSurfaceStandardResult,
    Uniqueness,
)
from fmu.datamodels.standard_results.enums import StandardResultName
from tests.utils import _get_pydantic_models_from_annotation

StandardResultAdapter = TypeAdapter(AnyStandardResult)

T0 = {"value": "2020-01-01T00:00:00", "label": "base"}
T1 = {"value": "2018-01-01T00:00:00", "label": "monitor"}


@pytest.mark.parametrize("name", list(StandardResultName))
def test_all_standard_results_in_anystandardresult(name: StandardResultName) -> None:
    """Every StandardResultName resolves to a valid AnyStandardResult."""
    standard_result = StandardResultAdapter.validate_python({"name": name})
    assert isinstance(standard_result, AnyStandardResult)


@pytest.mark.parametrize("attribute", list(IdentifyingAttribute))
def test_identifying_attributes_exist_in_data_model(
    attribute: IdentifyingAttribute,
) -> None:
    """Every identifying attribute is the path to a field in the data block."""
    block, *parts = attribute.split(".")
    assert block == "data"

    models = _get_pydantic_models_from_annotation(
        data.AnyData.model_fields["root"].annotation
    )
    for part in parts:
        fields = [m.model_fields[part] for m in models if part in m.model_fields]
        assert fields, f"'{part}' in '{attribute}' is not a field in the data model"
        models = [
            model
            for field in fields
            for model in _get_pydantic_models_from_annotation(field.annotation)
        ]


def test_standard_result_requires_identifying_attributes(
    fluid_contact_metadata: dict,
) -> None:
    """A standard result is not valid without the attributes that identify it."""
    metadata = fluid_contact_metadata
    metadata["data"]["standard_result"] = {"name": "fluid_contact_surface"}
    FmuResults.model_validate(metadata)

    # The same data without a fluid contact is valid as another standard result,
    metadata["data"]["content"] = "depth"
    del metadata["data"]["fluid_contact"]
    metadata["data"]["standard_result"] = {"name": "structure_depth_surface"}
    FmuResults.model_validate(metadata)

    # but not as one that is identified by its fluid contact.
    metadata["data"]["standard_result"] = {"name": "fluid_contact_surface"}
    with pytest.raises(ValidationError, match=r"data\.fluid_contact\.contact"):
        FmuResults.model_validate(metadata)


@pytest.mark.parametrize(
    "attributes, time, valid",
    [
        ((IdentifyingAttribute.time_t0,), None, False),
        ((IdentifyingAttribute.time_t0,), {"t0": T0}, True),
        (
            (IdentifyingAttribute.time_t0, IdentifyingAttribute.time_t1),
            {"t0": T0},
            False,
        ),
        (
            (IdentifyingAttribute.time_t0, IdentifyingAttribute.time_t1),
            {"t0": T0, "t1": T1},
            True,
        ),
    ],
)
def test_time_dependent_standard_result_requires_time(
    monkeypatch: pytest.MonkeyPatch,
    fluid_contact_metadata: dict,
    attributes: tuple[IdentifyingAttribute, ...],
    time: dict[str, Any] | None,
    valid: bool,
) -> None:
    """A standard result identified by time must have the timestamps set."""
    monkeypatch.setattr(
        FluidContactSurfaceStandardResult,
        "uniqueness",
        Uniqueness(within=FMUContext.realization, attributes=attributes),
    )
    metadata = fluid_contact_metadata
    metadata["data"]["standard_result"] = {"name": "fluid_contact_surface"}
    if time is not None:
        metadata["data"]["time"] = time

    if valid:
        FmuResults.model_validate(metadata)
    else:
        with pytest.raises(ValidationError, match=r"data\.time\.t[01]\.value"):
            FmuResults.model_validate(metadata)
