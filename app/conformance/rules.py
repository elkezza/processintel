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


@dataclass(frozen=True)
class EventuallyFollows:
    """Represents a eventual follow constarnt between two activites.

    Attributes
    ----------
    first_activity : str
        The required first activity.

    second_activity : str
        The required activity that must happens later after the first activity.
    """

    first_activity: str
    second_activity: str


@dataclass(frozen=True)
class DirectlyFollows:
    """Represents a direct follow constarnt between two activites.

    Attributes
    ----------
    first_activity : str
        The required first activity.

    second_activity : str
        The required activity that must happens right after the first activity.
    """

    first_activity: str
    second_activity: str
