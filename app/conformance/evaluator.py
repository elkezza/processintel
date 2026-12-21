from app.conformance.parser import StartsWith
from app.conformance.rules import EndsWith
from app.conformance.rules import EventuallyFollows


def evaluate_rule(rule: StartsWith | EndsWith | EventuallyFollows, treca: list[str]) -> bool:
    """Evaluate conformance rule  against a treca.

    Parameters
    ----------
    rule : StartsWith | EndsWith | EventuallyFollows
        the reqiured conformance rule
    trace : list[str]
        the activities of trace in execution ordre
    Returns
    -------
    bool
        true if the trace satidfies the ruleotherwise false.
        an empty trace returns false.

    Raises
    -------
    TypeError
        if the rule is not supported.
    """
    if isinstance(rule, StartsWith):
        return len(treca) > 0 and treca[0] == rule.activity

    if isinstance(rule, EndsWith):
        return len(treca) > 0 and treca[-1] == rule.activity

    if isinstance(rule, EventuallyFollows):
        pending = False

        for activity in treca:
            if activity == rule.second_activity:
                pending = False

            if activity == rule.first_activity:
                pending = True

        return not pending

    raise TypeError("Unsupported conformance rule.")
