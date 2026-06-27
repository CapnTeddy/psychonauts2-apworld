from dataclasses import dataclass
from Options import Toggle, PerGameCommonOptions

class IncludeFigments(Toggle):
    """Each figment pickup is a check
    Warning: this adds 1300 locations and filler items"""
    display_name = "Figmentsanity"
    default = False

class IncludePsiCards(Toggle):
    """Include Psi Card as randomized locations"""
    display_name = "Include Psi Cards"
    default = True

class StartWithLevitation(Toggle):
    """Start the game with the Levitation power already unlocked."""
    display_name = "Start with Levitation"
    default = True

@dataclass
class Psychonauts2Options(PerGameCommonOptions):
    include_figments: IncludeFigments
    include_psi_cards: IncludePsiCards
    start_with_levitation: StartWithLevitation