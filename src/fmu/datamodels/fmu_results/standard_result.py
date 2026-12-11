from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType
from typing import Annotated, Any, ClassVar, Final, Literal, get_args, get_origin

from pydantic import (
    AnyHttpUrl,
    BaseModel,
    Field,
    RootModel,
)

from fmu.datamodels.standard_results import (
    ErtParametersSchema,
    FieldOutlineSchema,
    FluidContactOutlineSchema,
    InplaceVolumesSchema,
    ModelStratigraphyHorizonsSchema,
    ModelStratigraphyZonesSchema,
    PvtSchema,
    RelpermSchema,
    SimulatorFipregionsMappingSchema,
    SimulatorZoneLayerMappingSchema,
    StandardResultName,
    StratigraphyMappingSchema,
    StructureDepthFaultLinesSchema,
    WellboreMappingSchema,
)
from fmu.datamodels.standard_results.ert_observations_breakthrough import (
    ErtObservationsBreakthroughSchema,
)
from fmu.datamodels.standard_results.ert_observations_rft import (
    ErtObservationsRftSchema,
)
from fmu.datamodels.standard_results.ert_observations_seismic import (
    ErtObservationsSeismicSchema,
)
from fmu.datamodels.standard_results.ert_observations_summary import (
    ErtObservationsSummarySchema,
)
from fmu.datamodels.standard_results.simulator_inplace_volumes import (
    SimulatorInplaceVolumesSchema,
)
from fmu.datamodels.types import VersionStr

from .enums import FMUContext, ObjectMetadataClass

IdentityScope = Literal[FMUContext.ensemble, FMUContext.realization]

_SCOPE_PATHS: Final[dict[FMUContext, tuple[str, ...]]] = {
    FMUContext.ensemble: ("fmu.case.uuid", "fmu.ensemble.name"),
    FMUContext.realization: (
        "fmu.case.uuid",
        "fmu.ensemble.name",
        "fmu.realization.id",
    ),
}

_EXCLUDED_SCOPE_PATHS: Final[dict[FMUContext, tuple[str, ...]]] = {
    FMUContext.ensemble: ("fmu.realization.id", "fmu.aggregation.operation"),
    FMUContext.realization: ("fmu.aggregation.operation",),
}


def _get_nested_path(metadata: Mapping[str, Any], path: str) -> Any:
    current: Any = metadata
    for part in path.split("."):
        if not isinstance(current, Mapping) or part not in current:
            return None
        current = current[part]
    return current


@dataclass(frozen=True, slots=True)
class StandardResultIdentity:
    """Declares what canonical metadata paths uniquely identify one document.

    ``scope`` defines normative path presence/absence semantics (via ``paths``
    and ``excluded_paths``), not a literal match on ``fmu.context.stage``.
    Consumers may equivalently pin ``fmu.ensemble.uuid`` or
    ``fmu.realization.uuid`` where those derive from the case, ensemble, and
    realization identifiers.
    """

    object_class: ObjectMetadataClass
    scope: IdentityScope = FMUContext.realization
    key: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.scope, FMUContext) or self.scope not in _SCOPE_PATHS:
            supported = [s.value for s in _SCOPE_PATHS]
            raise ValueError(
                f"Unsupported identity scope {self.scope!r}; "
                f"expected one of {supported}."
            )

    @property
    def paths(self) -> tuple[str, ...]:
        """All canonical FMU metadata paths required for uniqueness."""
        return _SCOPE_PATHS[self.scope] + self.key

    @property
    def excluded_paths(self) -> tuple[str, ...]:
        """FMU metadata paths that must be absent for documents in this scope."""
        return _EXCLUDED_SCOPE_PATHS[self.scope]

    def of(self, metadata: Mapping[str, Any]) -> tuple[Any, ...]:
        """Extract an unchecked within-variant identity tuple from metadata.

        This projects ``self.paths`` without validating ``class``,
        ``excluded_paths``, or missing values, and does not include
        ``data.standard_result.name`` or ``object_class``. Consumers deduplicating
        heterogeneous collections should pair the result with
        ``(standard_result_name, self.object_class)`` and verify exclusions.
        """
        return tuple(_get_nested_path(metadata, path) for path in self.paths)

    def to_dict(self) -> dict[str, Any]:
        """Serialize this identity declaration to plain JSON-compatible data."""
        return {
            "object_class": self.object_class.value,
            "scope": self.scope.value,
            "key": list(self.key),
            "paths": list(self.paths),
            "excluded_paths": list(self.excluded_paths),
        }


_ENSEMBLE_TABLE: Final = (
    StandardResultIdentity(ObjectMetadataClass.table, FMUContext.ensemble),
)
_REALIZATION_TABLE: Final = (StandardResultIdentity(ObjectMetadataClass.table),)
_NAMED_SURFACE: Final = (
    StandardResultIdentity(ObjectMetadataClass.surface, key=("data.name",)),
)
_NAMED_POLYGONS: Final = (
    StandardResultIdentity(ObjectMetadataClass.polygons, key=("data.name",)),
)


class FileSchema(BaseModel):
    """The schema identifying the format of a standard result."""

    version: VersionStr
    """The version of the standard result schema."""

    url: AnyHttpUrl
    """The url to the standard result schema."""


class StandardResult(BaseModel):
    """
    The ``standard_result`` field contains information about which standard result this
    data object represents.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = ()
    """Uniqueness declarations for this standard result (empty if not yet defined)."""

    name: StandardResultName
    """The identifying standard result name for this data object."""

    file_schema: FileSchema | None = Field(default=None)
    """The schema identifying the format of the standard result."""


class ErtObservationsRftStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'observations_rft' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.observations_rft]
    """The identifying name for the 'observations_rft' standard result."""

    file_schema: FileSchema = FileSchema(
        version=ErtObservationsRftSchema.VERSION,
        url=AnyHttpUrl(ErtObservationsRftSchema.url()),
    )
    """The schema identifying the format of the 'observations_rft' standard result."""


class ErtObservationsSummaryStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'observations_summary' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.observations_summary]
    """The identifying name for the 'observations_summary' standard result."""

    file_schema: FileSchema = FileSchema(
        version=ErtObservationsSummarySchema.VERSION,
        url=AnyHttpUrl(ErtObservationsSummarySchema.url()),
    )
    """
    The schema identifying the format of the 'observations_summary' standard
    result.
    """


class ErtObservationsBreakthroughStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'observations_breakthrough' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.observations_breakthrough]
    """The identifying name for the 'observations_breakthrough' standard result."""

    file_schema: FileSchema = FileSchema(
        version=ErtObservationsBreakthroughSchema.VERSION,
        url=AnyHttpUrl(ErtObservationsBreakthroughSchema.url()),
    )
    """
    The schema identifying the format of the 'observations_breakthrough' standard
    result.
    """


class ErtObservationsSeismicStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'observations_seismic' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.observations_seismic]
    """The identifying name for the 'observations_seismic' standard result."""

    file_schema: FileSchema = FileSchema(
        version=ErtObservationsSeismicSchema.VERSION,
        url=AnyHttpUrl(ErtObservationsSeismicSchema.url()),
    )
    """
    The schema identifying the format of the 'observations_seismic' standard
    result.
    """


class ErtParametersStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'parameters' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.parameters]
    """The identifying name for the 'parameters' standard result."""

    file_schema: FileSchema = FileSchema(
        version=ErtParametersSchema.VERSION,
        url=AnyHttpUrl(ErtParametersSchema.url()),
    )
    """The schema identifying the format of the 'parameters' standard result."""


class InplaceVolumesStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'inplace_volumes' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = (
        StandardResultIdentity(ObjectMetadataClass.table, key=("data.name",)),
    )

    name: Literal[StandardResultName.inplace_volumes]
    """The identifying name for the 'inplace_volumes' standard result."""

    file_schema: FileSchema = FileSchema(
        version=InplaceVolumesSchema.VERSION,
        url=AnyHttpUrl(InplaceVolumesSchema.url()),
    )
    """The schema identifying the format of the 'inplace_volumes' standard result."""


class SimulatorFipregionsMappingStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'simulator_fipregions_mapping'
    standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _REALIZATION_TABLE

    name: Literal[StandardResultName.simulator_fipregions_mapping]
    """The identifying name for the 'simulator_fipregions_mapping' standard result."""

    file_schema: FileSchema = FileSchema(
        version=SimulatorFipregionsMappingSchema.VERSION,
        url=AnyHttpUrl(SimulatorFipregionsMappingSchema.url()),
    )
    """
    The schema identifying the format of the 'simulator_fipregions_mapping'
    standard result.
    """


class SimulatorInplaceVolumesStandardResult(StandardResult):
    """
    This class contains metadata for the 'simulator_inplace_volumes'
    standard result.
    """

    name: Literal[StandardResultName.simulator_inplace_volumes]
    """The identifying name for the 'simulator_inplace_volumes' standard result."""

    file_schema: FileSchema = FileSchema(
        version=SimulatorInplaceVolumesSchema.VERSION,
        url=AnyHttpUrl(SimulatorInplaceVolumesSchema.url()),
    )
    """
    The schema identifying the format of the 'simulator_inplace_volumes'
    standard result.
    """


class SimulatorZoneLayerMappingStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'simulator_zone_layer_mapping'
    standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _REALIZATION_TABLE

    name: Literal[StandardResultName.simulator_zone_layer_mapping]
    """The identifying name for the 'simulator_zone_layer_mapping' standard result."""

    file_schema: FileSchema = FileSchema(
        version=SimulatorZoneLayerMappingSchema.VERSION,
        url=AnyHttpUrl(SimulatorZoneLayerMappingSchema.url()),
    )
    """
    The schema identifying the format of the 'simulator_zone_layer_mapping'
    standard result.
    """


class StratigraphyMappingStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'stratigraphy_mapping' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.stratigraphy_mapping]
    """The identifying name for the 'stratigraphy_mapping' standard result."""

    file_schema: FileSchema = FileSchema(
        version=StratigraphyMappingSchema.VERSION,
        url=AnyHttpUrl(StratigraphyMappingSchema.url()),
    )
    """
    The schema identifying the format of the 'stratigraphy_mapping'
    standard result.
    """


class WellboreMappingStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'wellbore_mapping' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.wellbore_mapping]
    """The identifying name for the 'wellbore_mapping' standard result."""

    file_schema: FileSchema = FileSchema(
        version=WellboreMappingSchema.VERSION,
        url=AnyHttpUrl(WellboreMappingSchema.url()),
    )
    """
    The schema identifying the format of the 'wellbore_mapping'
    standard result.
    """


class ModelStratigraphyHorizonsStandardResult(StandardResult):
    """Metadata for the 'model_stratigraphy_horizons' standard result."""

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.model_stratigraphy_horizons]

    file_schema: FileSchema = FileSchema(
        version=ModelStratigraphyHorizonsSchema.VERSION,
        url=AnyHttpUrl(ModelStratigraphyHorizonsSchema.url()),
    )


class ModelStratigraphyZonesStandardResult(StandardResult):
    """Metadata for the 'model_stratigraphy_zones' standard result."""

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _ENSEMBLE_TABLE

    name: Literal[StandardResultName.model_stratigraphy_zones]

    file_schema: FileSchema = FileSchema(
        version=ModelStratigraphyZonesSchema.VERSION,
        url=AnyHttpUrl(ModelStratigraphyZonesSchema.url()),
    )


class StructureDepthSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_surface' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_SURFACE

    name: Literal[StandardResultName.structure_depth_surface]
    """The identifying name for the 'structure_depth_surface' standard result."""


class StructureDepthFaultSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_fault_surface'
    standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_SURFACE

    name: Literal[StandardResultName.structure_depth_fault_surface]
    """The identifying name for the 'structure_depth_fault_surface' standard result."""


class StructureTimeSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_time_surface' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_SURFACE

    name: Literal[StandardResultName.structure_time_surface]
    """The identifying name for the 'structure_time_surface' standard result."""


class GridExtractedDepthSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the "grid_extracted_depth_surface' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_SURFACE

    name: Literal[StandardResultName.grid_extracted_depth_surface]
    """The identifying name for the 'grid_extracted_depth_surface' standard result."""


class GridModelStaticStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the "grid_model_static' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = (
        StandardResultIdentity(ObjectMetadataClass.cpgrid, key=("data.name",)),
        StandardResultIdentity(
            ObjectMetadataClass.cpgrid_property,
            key=("data.geometry.name", "data.property.attribute"),
        ),
    )

    name: Literal[StandardResultName.grid_model_static]
    """The identifying name for the 'grid_model_static' standard result."""


class StructureDepthIsochoreStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_isochore' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_SURFACE

    name: Literal[StandardResultName.structure_depth_isochore]
    """The identifying name for the 'structure_depth_isochore' standard result."""


class StructureDepthFaultLinesStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_fault_lines' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = _NAMED_POLYGONS

    name: Literal[StandardResultName.structure_depth_fault_lines]
    """The identifying name for the 'structure_depth_fault_lines' standard result."""

    file_schema: FileSchema = FileSchema(
        version=StructureDepthFaultLinesSchema.VERSION,
        url=AnyHttpUrl(StructureDepthFaultLinesSchema.url()),
    )
    """
    The schema identifying the format of the 'structure_depth_fault_lines'
    standard result.
    """


class FieldOutlineStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'field_outline' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = (
        StandardResultIdentity(ObjectMetadataClass.polygons),
    )

    name: Literal[StandardResultName.field_outline]
    """The identifying name for the 'field_outline' standard result."""

    file_schema: FileSchema = FileSchema(
        version=FieldOutlineSchema.VERSION,
        url=AnyHttpUrl(FieldOutlineSchema.url()),
    )
    """
    The schema identifying the format of the 'field_outline' standard result.
    """


class FluidContactSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'fluid_contact_surface' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = (
        StandardResultIdentity(
            ObjectMetadataClass.surface,
            key=("data.name", "data.fluid_contact.contact"),
        ),
    )

    name: Literal[StandardResultName.fluid_contact_surface]
    """The identifying name for the 'fluid_contact_surface' standard result."""


class FluidContactOutlineStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'fluid_contact_outline' standard result.
    """

    identities: ClassVar[tuple[StandardResultIdentity, ...]] = (
        StandardResultIdentity(
            ObjectMetadataClass.polygons,
            key=("data.name", "data.fluid_contact.contact"),
        ),
    )

    name: Literal[StandardResultName.fluid_contact_outline]
    """The identifying name for the 'fluid_contact_outline' standard result."""

    file_schema: FileSchema = FileSchema(
        version=FluidContactOutlineSchema.VERSION,
        url=AnyHttpUrl(FluidContactOutlineSchema.url()),
    )
    """
    The schema identifying the format of the 'fluid_contact_outline' standard result.
    """


class LiftCurvesStandardResult(StandardResult):
    """This class contains metadata for the 'lift_curves' standard result."""

    name: Literal[StandardResultName.lift_curves]
    """The identifying name for the 'lift_curves' standard result."""


class ProductionNetworkStandardResult(StandardResult):
    """This class contains metadata for the 'production_network' standard result."""

    name: Literal[StandardResultName.production_network]
    """The identifying name for the 'production_network' standard result."""


class PvtStandardResult(StandardResult):
    """This class contains metadata for the 'pvt' standard result."""

    name: Literal[StandardResultName.pvt]
    """The identifying name for the 'pvt' standard result."""

    file_schema: FileSchema = FileSchema(
        version=PvtSchema.VERSION,
        url=AnyHttpUrl(PvtSchema.url()),
    )
    """The schema identifying the format of the 'pvt' standard result."""


class RelpermStandardResult(StandardResult):
    """This class contains metadata for the 'relperm' standard result."""

    name: Literal[StandardResultName.relperm]
    """The identifying name for the 'relperm' standard result."""

    file_schema: FileSchema = FileSchema(
        version=RelpermSchema.VERSION,
        url=AnyHttpUrl(RelpermSchema.url()),
    )
    """The schema identifying the format of the 'relperm' standard result."""


class RftStandardResult(StandardResult):
    """This class contains metadata for the 'rft' standard result."""

    name: Literal[StandardResultName.rft]
    """The identifying name for the 'rft' standard result."""


class SimulationTimeseriesStandardResult(StandardResult):
    """This class contains metadata for the 'simulationtimeseries' standard result."""

    name: Literal[StandardResultName.simulationtimeseries]
    """The identifying name for the 'simulationtimeseries' standard result."""


class TransmissibilitiesStandardResult(StandardResult):
    """This class contains metadata for the 'transmissibilities' standard result."""

    name: Literal[StandardResultName.transmissibilities]
    """The identifying name for the 'transmissibilities' standard result."""


class WellCompletionsStandardResult(StandardResult):
    """This class contains metadata for the 'well_completions' standard result."""

    name: Literal[StandardResultName.well_completions]
    """The identifying name for the 'well_completions' standard result."""


class AnyStandardResult(RootModel):
    """
    The ``standard result`` field contains information about which standard result this
    data object represents. Data that is tagged as such is a standard result from FMU
    that conforms to a specified standard.

    This class, ``AnyStandardResult``, acts as a container for different standard
    results, with the exact standard result being identified by the
    ``standard_result.name`` field.
    """

    root: Annotated[
        ErtObservationsRftStandardResult
        | ErtObservationsSummaryStandardResult
        | ErtObservationsBreakthroughStandardResult
        | ErtObservationsSeismicStandardResult
        | ErtParametersStandardResult
        | FieldOutlineStandardResult
        | InplaceVolumesStandardResult
        | ModelStratigraphyHorizonsStandardResult
        | ModelStratigraphyZonesStandardResult
        | SimulatorFipregionsMappingStandardResult
        | SimulatorZoneLayerMappingStandardResult
        | SimulatorInplaceVolumesStandardResult
        | StratigraphyMappingStandardResult
        | StructureDepthSurfaceStandardResult
        | StructureDepthFaultSurfaceStandardResult
        | StructureTimeSurfaceStandardResult
        | GridExtractedDepthSurfaceStandardResult
        | GridModelStaticStandardResult
        | StructureDepthIsochoreStandardResult
        | StructureDepthFaultLinesStandardResult
        | FluidContactSurfaceStandardResult
        | FluidContactOutlineStandardResult
        | LiftCurvesStandardResult
        | ProductionNetworkStandardResult
        | PvtStandardResult
        | RelpermStandardResult
        | RftStandardResult
        | SimulationTimeseriesStandardResult
        | TransmissibilitiesStandardResult
        | WellCompletionsStandardResult
        | WellboreMappingStandardResult,
        Field(discriminator="name"),
    ]


def _build_identity_registry() -> dict[
    StandardResultName, tuple[StandardResultIdentity, ...]
]:
    root_ann = AnyStandardResult.model_fields["root"].annotation
    if get_origin(root_ann) is Annotated:
        root_ann = get_args(root_ann)[0]
    registry: dict[StandardResultName, tuple[StandardResultIdentity, ...]] = {}
    for cls in get_args(root_ann):
        name_literal = get_args(cls.model_fields["name"].annotation)[0]
        registry[name_literal] = cls.identities
    return registry


STANDARD_RESULT_IDENTITIES: Final[
    Mapping[StandardResultName, tuple[StandardResultIdentity, ...]]
] = MappingProxyType(_build_identity_registry())


def get_standard_result_identities(
    name: StandardResultName | str,
) -> tuple[StandardResultIdentity, ...]:
    """Return the uniqueness identity variant(s) for a standard result name.

    Returns an empty tuple for standard results whose strict identity contract
    has not yet been defined.
    """
    return STANDARD_RESULT_IDENTITIES[StandardResultName(name)]
