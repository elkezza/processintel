from dataclasses import dataclass


@dataclass(frozen=True)
class StartsWith:
    """Represents a constraint on the first activity of a trace.

    Attributes
    ----------
    activity : str
        The required first activity.
    """

    activity: str


@dataclass(frozen=True)
class EndsWith:
    """Represents a constraint on the first activity of a trace.

    Attributes
    ----------
    activity : str
        The required first activity.
    """

    activity: str

