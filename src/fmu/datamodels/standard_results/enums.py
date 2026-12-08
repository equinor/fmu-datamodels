from __future__ import annotations

from enum import StrEnum


class IndexColumnsStrEnum(StrEnum):
    @classmethod
    def index_columns(cls) -> list[str]:
        """Returns all values as the index columns."""
        return [m.value for m in cls]


class StandardResultName(StrEnum):
    """The standard result name of a given data object."""

    parameters = "parameters"
    observations_summary = "observations_summary"
    observations_rft = "observations_rft"
    observations_breakthrough = "observations_breakthrough"
    observations_seismic = "observations_seismic"
    field_outline = "field_outline"
    inplace_volumes = "inplace_volumes"
    simulator_fipregions_mapping = "simulator_fipregions_mapping"
    simulator_inplace_volumes = "simulator_inplace_volumes"
    simulator_zone_layer_mapping = "simulator_zone_layer_mapping"
    simulator_hc_thickness = "simulator_hc_thickness"
    simulator_mobile_hc_thickness = "simulator_mobile_hc_thickness"
    simulator_average_property = "simulator_average_property"
    structure_depth_surface = "structure_depth_surface"
    structure_time_surface = "structure_time_surface"
    grid_extracted_depth_surface = "grid_extracted_depth_surface"
    grid_model_static = "grid_model_static"
    model_stratigraphy_horizons = "model_stratigraphy_horizons"
    model_stratigraphy_zones = "model_stratigraphy_zones"
    stratigraphy_mapping = "stratigraphy_mapping"
    structure_depth_isochore = "structure_depth_isochore"
    structure_depth_fault_lines = "structure_depth_fault_lines"
    structure_depth_fault_surface = "structure_depth_fault_surface"
    fluid_contact_surface = "fluid_contact_surface"
    fluid_contact_outline = "fluid_contact_outline"
    wellbore_mapping = "wellbore_mapping"

    # Sim 2 Sumo
    lift_curves = "lift_curves"
    production_network = "production_network"
    pvt = "pvt"
    relperm = "relperm"
    rft = "rft"
    simulationtimeseries = "simulationtimeseries"
    transmissibilities = "transmissibilities"
    well_completions = "well_completions"


class SimulatorMaps:
    """Enumerations relevant to maps derived from reservoir simulation results."""

    class Fluid(StrEnum):
        """Hydrocarbon fluids a thickness map can represent."""

        oil = "oil"
        gas = "gas"

    class CriticalSaturationKeyword(StrEnum):
        """Simulator INIT keywords for critical saturation used for mobile maps."""

        SOWCR = "SOWCR"
        SOGCR = "SOGCR"
        SGCR = "SGCR"

    class HcThicknessMethod(StrEnum):
        """Method used to compute the hydrocarbon column per cell."""

        use_porv = "use_porv"
        """PORV * S_hc / (DX * DY); honours the simulator pore volume."""


class InplaceVolumes:
    """Enumerations relevant to inplace volumes tables."""

    class Fluid(StrEnum):
        """Fluid types used as values in the FLUID column."""

        oil = "oil"
        gas = "gas"
        water = "water"

    class TableIndexColumns(StrEnum):
        """The index columns for an inplace volumes table."""

        FLUID = "FLUID"
        ZONE = "ZONE"
        REGION = "REGION"
        FACIES = "FACIES"
        LICENSE = "LICENSE"

    class VolumetricColumns(StrEnum):
        """The value columns for an inplace volumes table."""

        BULK = "BULK"
        NET = "NET"
        PORV = "PORV"
        HCPV = "HCPV"
        STOIIP = "STOIIP"
        GIIP = "GIIP"
        ASSOCIATEDGAS = "ASSOCIATEDGAS"
        ASSOCIATEDOIL = "ASSOCIATEDOIL"

    @staticmethod
    def index_columns() -> list[str]:
        """Returns a list of the index columns."""
        return [k.value for k in InplaceVolumes.TableIndexColumns]

    @staticmethod
    def required_index_columns() -> list[str]:
        return [
            InplaceVolumes.TableIndexColumns.FLUID.value,
            InplaceVolumes.TableIndexColumns.ZONE.value,
            InplaceVolumes.TableIndexColumns.REGION.value,
        ]

    @staticmethod
    def value_columns() -> list[str]:
        """Returns a list of the value columns."""
        return [k.value for k in InplaceVolumes.VolumetricColumns]

    @staticmethod
    def required_value_columns() -> list[str]:
        """Returns a list of the value columns."""
        return [
            InplaceVolumes.VolumetricColumns.BULK.value,
            InplaceVolumes.VolumetricColumns.NET.value,
            InplaceVolumes.VolumetricColumns.PORV.value,
            InplaceVolumes.VolumetricColumns.HCPV.value,
        ]

    @staticmethod
    def required_columns() -> list[str]:
        """Returns a list of the columns required at export."""
        return (
            InplaceVolumes.required_index_columns()
            + InplaceVolumes.required_value_columns()
        )

    @staticmethod
    def table_columns() -> list[str]:
        """Returns a list of all table columns."""
        return InplaceVolumes.index_columns() + InplaceVolumes.value_columns()


class FaultLines:
    """Enumerations relevant to fault lines tables."""

    class TableIndexColumns(StrEnum):
        """The index columns for a fault lines table."""

        POLY_ID = "POLY_ID"
        NAME = "NAME"

    @staticmethod
    def index_columns() -> list[str]:
        """Returns a list of the index columns."""
        return [k.value for k in FaultLines.TableIndexColumns]


class ErtObservations:
    """Enumerations relevant to observations tables extracted from Ert storage."""

    class RftColumns(IndexColumnsStrEnum):
        """The index columns for a rft observations table."""

        response_key = "response_key"
        property = "property"
        well = "well"
        date = "date"
        zone = "zone"

    class SummaryColumns(IndexColumnsStrEnum):
        """The index columns for a summary observations table."""

        response_key = "response_key"
        time = "time"

    class BreakthroughColumns(IndexColumnsStrEnum):
        """The index columns for a breakthrough observations table."""

        response_key = "response_key"
        time = "time"

    class SeismicColumns(IndexColumnsStrEnum):
        """The index columns for a seismic observations table."""

        response_key = "response_key"


class ModelStratigraphy:
    """Enumerations relevant to model stratigraphy tables."""

    class ZonesColumns(IndexColumnsStrEnum):
        """The index columns for a model stratigraphy zones table."""

        name = "name"
        top_horizon_name = "top_horizon_name"
        base_horizon_name = "base_horizon_name"

    class HorizonsColumns(IndexColumnsStrEnum):
        """The index columns for a model stratigraphy horizons table."""

        name = "name"
        type = "type"


class SimulatorFipregionsMapping:
    """Enumerations relevant to simulator fipregions mapping tables."""

    class TableIndexColumns(StrEnum):
        """The index columns for a simulator fipregions mapping table."""

        FIPNUM = "FIPNUM"
        ZONE = "ZONE"
        REGION = "REGION"

    @staticmethod
    def index_columns() -> list[str]:
        """Returns a list of the index columns."""
        return [k.value for k in SimulatorFipregionsMapping.TableIndexColumns]


class SimulatorZoneLayerMapping:
    """Enumerations relevant to simulator zone layer mapping tables."""

    class TableIndexColumns(StrEnum):
        """The index columns for a simulator zone layer mapping table."""

        LAYER = "LAYER"
        ZONE = "ZONE"

    @staticmethod
    def index_columns() -> list[str]:
        """Returns a list of the index columns."""
        return [k.value for k in SimulatorZoneLayerMapping.TableIndexColumns]


class SimulatorTables:
    """Enumerations relevant to tables extracted from a flow simulator."""

    class LiftCurvesColumns(IndexColumnsStrEnum):
        """The index columns for a lift curves table."""

        TABLE_NUMBER = "TABLE_NUMBER"
        VFP_TYPE = "VFP_TYPE"
        RATE_TYPE = "RATE_TYPE"
        WFR_TYPE = "WFR_TYPE"
        GFR_TYPE = "GFR_TYPE"
        ALQ_TYPE = "ALQ_TYPE"
        PRESSURE_TYPE = "PRESSURE_TYPE"
        TAB_TYPE = "TAB_TYPE"
        UNIT_TYPE = "UNIT_TYPE"

    class ProductionNetworkColumns(IndexColumnsStrEnum):
        """The index columns for a production network table."""

        DATE = "DATE"
        CHILD = "CHILD"
        PARENT = "PARENT"
        KEYWORD = "KEYWORD"

    class PvtColumns(IndexColumnsStrEnum):
        """The index columns for a pvt table."""

        PVTNUM = "PVTNUM"
        KEYWORD = "KEYWORD"

    class TransmissibilitiesColumns(IndexColumnsStrEnum):
        """The index columns for a transmissibilities table."""

        DIR = "DIR"

    class RelpermColumns(IndexColumnsStrEnum):
        """The index columns for a relperm table."""

        SATNUM = "SATNUM"

    class RftColumns(IndexColumnsStrEnum):
        """The index columns for an rft table."""

        WELL = "WELL"
        DATE = "DATE"

    class SimulationTimeseriesColumns(IndexColumnsStrEnum):
        """The index columns for a simulation timeseries table."""

        DATE = "DATE"

    class WellCompletionsColumns(IndexColumnsStrEnum):
        """The index columns for a well completions table."""

        WELL = "WELL"
        DATE = "DATE"
        ZONE = "ZONE"

    class SimulatorInplaceVolumesColumns(IndexColumnsStrEnum):
        """The index columns for a simulator inplace volumes table."""

        FIPNUM = "FIPNUM"
        DATE = "DATE"
        FLUID = "FLUID"
