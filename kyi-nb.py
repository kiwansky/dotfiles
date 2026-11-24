"""Decman source for kyi-nb (AMD CPU and GPU, DHCP/Wi-Fi via NetworkManager).

Run with:
    sudo decman --source /home/kyi/Source/dotfiles/kyi-nb.py
"""

import os
import sys

try:
    _here = os.path.dirname(os.path.abspath(__file__))
except NameError:
    _here = os.getcwd()
if _here not in sys.path:
    sys.path.insert(0, _here)

import decman

from modules import files_path
from modules.apps import Apps
from modules.audio import Audio
from modules.base import Base
from modules.bluetooth import Bluetooth
from modules.devtools import DevTools
from modules.dux import DuxShell
from modules.firefox import Firefox
from modules.gaming import Gaming
from modules.ghostty import Ghostty
from modules.git import Git
from modules.greeter import Greeter
from modules.hardware.kyi_nb import NotebookHardware
from modules.networking import Networking
from modules.niri import Niri
from modules.ssh import Ssh
from modules.ssh_agent import SshAgent
from modules.users import make_user_manager
from modules.zsh import Zsh

# Build AUR packages on disk, not in the /tmp tmpfs. A large build tree
# (orca-slicer builds all its deps) otherwise fills the RAM and the kernel
# kills the compiler.
if decman.aur is not None:
    decman.aur.build_dir = "/var/tmp/decman/build"

decman.modules += [
    # users first, so files owned by kyi can be installed on a fresh system
    make_user_manager(),
    Base(hostname="kyi-nb"),
    NotebookHardware(),
    Networking(static_wired=False),
    Ssh(authorized_keys=files_path("ssh", "authorized_keys")),
    SshAgent(),
    Bluetooth(),
    Audio(),
    Zsh(),
    Niri(outputs_kdl=files_path("niri", "outputs-kyi-nb.kdl")),
    DuxShell(),
    Greeter(),
    Ghostty(),
    Firefox(),
    Git(),
    Gaming(),  # remove this line if you don't want Steam on kyi-nb
    DevTools(),
    Apps(),
]
