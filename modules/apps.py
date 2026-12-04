"""Desktop applications: Signal, Obsidian and Bambu Studio.

Replaces the home-manager packages signal-desktop and bambu-studio (AUR).
"""

from decman import Module
from decman.plugins import aur, pacman


class Apps(Module):

    def __init__(self):
        super().__init__(name="apps")

    @pacman.packages
    def pacman_packages(self) -> set[str]:
        return {"obsidian", "signal-desktop"}

    @aur.packages
    def aur_packages(self) -> set[str]:
        return {"orca-slicer"}
