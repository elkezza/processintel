from app.conformance.parser import (
    StartsWith,
    EndsWith,
    EventuallyFollows,
    DirectlyFollows,
)


def evaluate_rule(
    rule: StartsWith | EndsWith | EventuallyFollows | DirectlyFollows, treca: list[str]
) -> bool:
    """Evaluate conformance rule  against a treca.

    Parameters
    ----------
    rule : StartsWith | EndsWith | EventuallyFollows | DirectlyFollows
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

    if isinstance(rule, DirectlyFollows):
        for index, activity in enumerate(treca):
            if activity == rule.first_activity:
                if index + 1 == len(treca):
                    return False

                if treca[index + 1] != rule.second_activity:
                    return False

        return True
    raise TypeError("Unsupported conformance rule.")
