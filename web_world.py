from worlds.AutoWorld import WebWorld
from BaseClasses import Tutorial


# required according to the apworld guide, barebones
class Psychonauts2WebWorld(WebWorld):
    game = "Psychonauts 2"
    theme = "grass"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Psychonauts 2 for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["CapnTeddy"],
    )
    tutorials = [setup_en]

    # If we have option groups and/or option presets, we need to specify these here as well.
    # option_groups = option_groups
    # options_presets = option_presets