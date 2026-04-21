# auth.py
from enum import IntEnum

class AutonomyLevel(IntEnum):
    ASSIST_ONLY = 0
    TIMED = 1
    CONDITIONAL = 2
    FULL = 3

# In a real app store in encrypted DB. For demo, simple global.
_user_autonomy = AutonomyLevel.ASSIST_ONLY

def set_autonomy(level:int):
    global _user_autonomy
    _user_autonomy = AutonomyLevel(level)

def get_autonomy():
    return _user_autonomy

def requires_confirmation(action_risk_level:int) -> bool:
    """
    Decide if an action needs confirmation.
    action_risk_level: 0 = low, 1 = medium, 2 = high
    """
    lvl = get_autonomy()
    if lvl == AutonomyLevel.FULL:
        # still require confirmation for high risk
        return action_risk_level >= 2
    if lvl == AutonomyLevel.CONDITIONAL:
        return action_risk_level >= 1
    if lvl == AutonomyLevel.TIMED:
        # timed autonomy only grants temporary permission; for demo treat like conditional for low risk
        return action_risk_level >= 1
    return True  # ASSIST_ONLY: always confirm
