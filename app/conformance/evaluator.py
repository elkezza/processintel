from app.conformance.parser import StartsWith


def evaluate_rule(rule: StartsWith, treca: list[str]) -> bool:
    """Evaluate start activity constraint against a treca.

    Parameters
    ----------
    rule : StartsWith
        the reqiured start activity constrint
    trace : list[str]
        the activities of trace in execution ordre
    Returns
    -------
    bool
        true if the trace starts with the required activity otherwise false.
        an empty trace returns false.
    """
    if len(treca) == 0:
        return False
    return treca[0] == rule.activity
