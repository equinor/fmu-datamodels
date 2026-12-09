import pytest
from pydantic import TypeAdapter

from fmu.datamodels.fmu_results.enums import FMUContext, ObjectMetadataClass
from fmu.datamodels.fmu_results.fmu_results import FmuResultsSchema
from fmu.datamodels.fmu_results.standard_result import (
    STANDARD_RESULT_IDENTITIES,
    AnyStandardResult,
    FluidContactSurfaceStandardResult,
    StandardResultIdentity,
    get_standard_result_identities,
)
from fmu.datamodels.standard_results.enums import StandardResultName

StandardResultAdapter = TypeAdapter(AnyStandardResult)


def _is_contractual_path(path: str) -> bool:
    contractual = set(FmuResultsSchema.CONTRACTUAL)
    if path in contractual:
        return True
    parts = path.split(".")
    return any(".".join(parts[:i]) in contractual for i in range(1, len(parts)))


@pytest.mark.parametrize("name", list(StandardResultName))
def test_all_standard_results_in_anystandardresult(name: StandardResultName) -> None:
    """Every StandardResultName resolves to a valid AnyStandardResult."""
    standard_result = StandardResultAdapter.validate_python({"name": name})
    assert isinstance(standard_result, AnyStandardResult)
    assert "identities" not in type(standard_result.root).model_fields


def test_identity_registry_covers_all_standard_result_names() -> None:
    assert set(STANDARD_RESULT_IDENTITIES) == set(StandardResultName)

    # Pin the exact unverified set so a new subclass cannot silently inherit ()
    expected_pending = {
        StandardResultName.lift_curves,
        StandardResultName.production_network,
        StandardResultName.pvt,
        StandardResultName.relperm,
        StandardResultName.rft,
        StandardResultName.simulationtimeseries,
        StandardResultName.simulator_inplace_volumes,
        StandardResultName.transmissibilities,
        StandardResultName.well_completions,
    }
    actual_pending = {n for n, ids in STANDARD_RESULT_IDENTITIES.items() if not ids}
    assert actual_pending == expected_pending

    with pytest.raises(TypeError):
        STANDARD_RESULT_IDENTITIES[StandardResultName.parameters] = ()  # type: ignore[index]

    with pytest.raises(ValueError):
        get_standard_result_identities("not_a_standard_result")

    with pytest.raises(ValueError, match="Unsupported identity scope"):
        StandardResultIdentity(ObjectMetadataClass.table, scope=FMUContext.case)  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="Unsupported identity scope"):
        StandardResultIdentity(ObjectMetadataClass.table, scope="ensemble")  # type: ignore[arg-type]


@pytest.mark.parametrize("name", list(StandardResultName))
def test_identity_paths_are_contractual_and_classes_distinct(
    name: StandardResultName,
) -> None:
    identities = get_standard_result_identities(name)
    seen_classes: set[ObjectMetadataClass] = set()
    for identity in identities:
        assert isinstance(identity, StandardResultIdentity)
        assert identity.object_class not in seen_classes
        seen_classes.add(identity.object_class)
        for path in identity.paths:
            assert _is_contractual_path(path), f"{name}: {path!r} is not contractual"
        for path in identity.excluded_paths:
            assert _is_contractual_path(path), (
                f"{name}: excluded path {path!r} is not contractual"
            )


def test_identity_declarations_for_key_patterns() -> None:
    # Ensemble singleton
    (params_id,) = get_standard_result_identities(StandardResultName.parameters)
    assert params_id.object_class == ObjectMetadataClass.table
    assert params_id.scope == FMUContext.ensemble
    assert params_id.paths == ("fmu.case.uuid", "fmu.ensemble.name")
    assert params_id.excluded_paths == (
        "fmu.realization.id",
        "fmu.aggregation.operation",
    )

    # Fluid contact surface
    (fcs_id,) = get_standard_result_identities("fluid_contact_surface")
    assert fcs_id == FluidContactSurfaceStandardResult.identities[0]
    assert fcs_id.paths == (
        "fmu.case.uuid",
        "fmu.ensemble.name",
        "fmu.realization.id",
        "data.name",
        "data.fluid_contact.contact",
    )

    # Multi-variant grid_model_static
    grid_ids = get_standard_result_identities(StandardResultName.grid_model_static)
    assert len(grid_ids) == 2
    assert {i.object_class for i in grid_ids} == {
        ObjectMetadataClass.cpgrid,
        ObjectMetadataClass.cpgrid_property,
    }

    # Unverified sim2sumo tables explicitly declare no strict identity yet
    assert get_standard_result_identities(StandardResultName.simulationtimeseries) == ()


def test_identity_of_and_to_dict() -> None:
    (fcs_id,) = get_standard_result_identities(StandardResultName.fluid_contact_surface)
    metadata = {
        "fmu": {
            "case": {"uuid": "15ce3b84-766f-4c93-9050-b154861f9100"},
            "ensemble": {"name": "iter-0"},
            "realization": {"id": 2},
        },
        "data": {
            "name": "TopVolantis",
            "fluid_contact": {"contact": "owc"},
        },
    }
    assert fcs_id.of(metadata) == (
        "15ce3b84-766f-4c93-9050-b154861f9100",
        "iter-0",
        2,
        "TopVolantis",
        "owc",
    )
    assert fcs_id.to_dict() == {
        "object_class": "surface",
        "scope": "realization",
        "key": ["data.name", "data.fluid_contact.contact"],
        "paths": [
            "fmu.case.uuid",
            "fmu.ensemble.name",
            "fmu.realization.id",
            "data.name",
            "data.fluid_contact.contact",
        ],
        "excluded_paths": ["fmu.aggregation.operation"],
    }
