from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ErtResponsesResultRowBase(BaseModel):
    """Represents the columns of a row shared by all Ert responses exports.

    The row of each Ert responses standard result derives from this class and adds
    the columns specific to its response type.

    These fields are the current agreed upon standard result. Changes to the fields or
    their validation should cause the version defined in every standard result schema
    deriving from this class to increase the version number in a way that corresponds
    to the schema versioning specification (i.e. they are a patch, minor, or major
    change)."""

    model_config = ConfigDict(use_attribute_docstrings=True)

    observation_id: str = Field(min_length=1)
    """Hash used to relate this response to its observation. Required."""

    realization: int
    """Index column. The realization this row represents. Required."""

    response_key: str
    """Index column. The response key this row represents. Required."""

    response_value: float | None
    """The simulated response value, or null if missing or invalid. Required."""

    error: Literal["invalid_zone", "not_in_grid", "no_response"] | None = Field(
        default=None
    )
    """The error associated with this response. Optional."""
