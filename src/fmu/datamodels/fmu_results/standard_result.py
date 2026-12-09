from __future__ import annotations

from typing import Annotated, Literal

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
    SimulatorMaps,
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


class SimulatorMapStandardResult(StandardResult):
    """Common fields for map standard results derived from simulation results."""

    zone_avg: bool = Field(default=False)
    """If True, each zone was collapsed vertically per IJ column before the map
    gridding (a faster but less accurate method)."""

    coarsen: int = Field(default=1, ge=1)
    """Only every n-th cell in I and J was used in the map gridding."""


class SimulatorHcThicknessStandardResult(SimulatorMapStandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'simulator_hc_thickness' standard result,
    the total hydrocarbon column per zone from a reservoir simulation.
    """

    name: Literal[StandardResultName.simulator_hc_thickness]
    """The identifying name for the 'simulator_hc_thickness' standard result."""

    fluid: SimulatorMaps.Fluid | None = Field(default=None)
    """The hydrocarbon fluid the thickness represents."""

    method: SimulatorMaps.HcThicknessMethod = SimulatorMaps.HcThicknessMethod.use_porv
    """Method used to compute the hydrocarbon column per cell."""


class SimulatorMobileHcThicknessStandardResult(SimulatorMapStandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'simulator_mobile_hc_thickness'
    standard result, the mobile (above critical saturation) hydrocarbon column
    per zone from a reservoir simulation.
    """

    name: Literal[StandardResultName.simulator_mobile_hc_thickness]
    """The identifying name for the 'simulator_mobile_hc_thickness' standard result."""

    fluid: SimulatorMaps.Fluid | None = Field(default=None)
    """The hydrocarbon fluid the thickness represents."""

    critical_saturation: SimulatorMaps.CriticalSaturationKeyword | None = Field(
        default=None
    )
    """The simulator keyword for the critical saturation subtracted from the
    fluid saturation."""

    method: SimulatorMaps.HcThicknessMethod = SimulatorMaps.HcThicknessMethod.use_porv
    """Method used to compute the hydrocarbon column per cell."""


class SimulatorPropertySurfaceStandardResult(SimulatorMapStandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'simulator_property_surface'
    standard result, a thickness-weighted vertical average of a simulator grid
    property per zone.
    """

    name: Literal[StandardResultName.simulator_property_surface]
    """The identifying name for the 'simulator_property_surface' standard result."""

    property: str | None = Field(default=None, examples=["PORO", "PRESSURE"])
    """The simulator grid property keyword that was averaged."""


class StratigraphyMappingStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represents.

    This class contains metadata for the 'stratigraphy_mapping' standard result.
    """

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

    name: Literal[StandardResultName.model_stratigraphy_horizons]

    file_schema: FileSchema = FileSchema(
        version=ModelStratigraphyHorizonsSchema.VERSION,
        url=AnyHttpUrl(ModelStratigraphyHorizonsSchema.url()),
    )


class ModelStratigraphyZonesStandardResult(StandardResult):
    """Metadata for the 'model_stratigraphy_zones' standard result."""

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

    name: Literal[StandardResultName.structure_depth_surface]
    """The identifying name for the 'structure_depth_surface' standard result."""


class StructureDepthFaultSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_fault_surface'
    standard result.
    """

    name: Literal[StandardResultName.structure_depth_fault_surface]
    """The identifying name for the 'structure_depth_fault_surface' standard result."""


class StructureTimeSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_time_surface' standard result.
    """

    name: Literal[StandardResultName.structure_time_surface]
    """The identifying name for the 'structure_time_surface' standard result."""


class GridExtractedDepthSurfaceStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the "grid_extracted_depth_surface' standard result.
    """

    name: Literal[StandardResultName.grid_extracted_depth_surface]
    """The identifying name for the 'grid_extracted_depth_surface' standard result."""


class GridModelStaticStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the "grid_model_static' standard result.
    """

    name: Literal[StandardResultName.grid_model_static]
    """The identifying name for the 'grid_model_static' standard result."""


class StructureDepthIsochoreStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_isochore' standard result.
    """

    name: Literal[StandardResultName.structure_depth_isochore]
    """The identifying name for the 'structure_depth_isochore' standard result."""


class StructureDepthFaultLinesStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'structure_depth_fault_lines' standard result.
    """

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

    name: Literal[StandardResultName.fluid_contact_surface]
    """The identifying name for the 'fluid_contact_surface' standard result."""


class FluidContactOutlineStandardResult(StandardResult):
    """
    The ``standard_result`` field contains information about which standard results this
    data object represent.
    This class contains metadata for the 'fluid_contact_outline' standard result.
    """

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
        | SimulatorHcThicknessStandardResult
        | SimulatorMobileHcThicknessStandardResult
        | SimulatorPropertySurfaceStandardResult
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
