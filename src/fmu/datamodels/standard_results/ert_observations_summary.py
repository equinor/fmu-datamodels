from datetime import datetime
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, RootModel

from fmu.datamodels._schema_base import FMU_SCHEMAS_PATH, SchemaBase
from fmu.datamodels.types import VersionStr


class ErtObservationsSummaryResultRow(BaseModel):
    """Represents the columns of a row in a Ert summary observation export.

    These fields are the current agreed upon standard result. Changes to the fields or
    their validation should cause the version defined in the standard result schema to
    increase the version number in a way that corresponds to the schema versioning
    specification (i.e. they are a patch, minor, or major change)."""

    model_config = ConfigDict(use_attribute_docstrings=True)

    observation_id: str | None = Field(default=None)
    """Hash used to relate this observation to its response. Optional."""

    realization: int | None = Field(default=None)
    """The realization used to match this observation. Optional."""

    response_key: str
    """Index column. The response key this row represents. Required."""

    time: datetime
    """Index column. The datetime in millisecond precision this row represents. 
    Required."""

    observation_value: float
    """The observation value this row represents. Required."""

    observation_error: float
    """The observation error in std this row represents. Required."""

    east: float | None = Field(default=None)
    """The east coordinate this row represents. Optional."""

    north: float | None = Field(default=None)
    """The north coordinate this row represents. Optional."""


class ErtObservationsSummaryResult(RootModel):
    """Represents the resultant Ert summary observations parquet file, which is
    naturally a list of rows.

    Consumers who retrieve this parquet file must read it into a json-dictionary
    equivalent format to validate it against the schema."""

    root: list[ErtObservationsSummaryResultRow]


class ErtObservationsSummarySchema(SchemaBase):
    """This class represents the schema that is used to validate the Ert summary
    observations table being exported. This means that the version, schema filename,
    and schema location corresponds directly with the values and their validation
    constraints, documented above."""

    VERSION: VersionStr = "1.0.0"
    """The version of this schema."""

    VERSION_CHANGELOG: str = """
    #### 1.0.0

    - Changed observation IDs to hashes and added realization.

    #### 0.2.0

    - Added optional `observation_id` field to relate observations to responses.

    #### 0.1.1

    - Added attribute docstrings to all fields in the 
    ErtObservationsSummaryResultRow model.

    #### 0.1.0

    This is the initial schema version.
    """

    FILENAME: str = "ert_observations_summary.json"
    """The filename this schema is written to."""

    PATH: Path = FMU_SCHEMAS_PATH / "file_formats" / VERSION / FILENAME
    """The local and URL path of this schema."""

    @classmethod
    def dump(cls) -> dict[str, Any]:
        return ErtObservationsSummaryResult.model_json_schema(
            schema_generator=cls.default_generator()
        )
