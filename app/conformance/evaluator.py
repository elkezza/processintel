from app.conformance.parser import StartsWith
from app.conformance.rules import EndsWith


def evaluate_rule(rule: StartsWith, treca: list[str]) -> bool:
    """Evaluate conformance rule  against a treca.

    Parameters
    ----------
    rule : StartsWith | EndsWith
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
    if len(treca) == 0:
        return False

    if isinstance(rule, StartsWith):
        return treca[0] == rule.activity

    if isinstance(rule, EndsWith):
        return treca[-1] == rule.activity

    raise TypeError("Unsupported conformance rule")
