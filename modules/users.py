"""User accounts.

Replaces users.users."kyi" from the NixOS config.

Notes:
  - The "networkmanager" group does not exist on Arch; NetworkManager is
    controlled through polkit and wheel membership instead.
  - Set the password manually once: passwd kyi
  - The subuid/subgid range is what rootless Docker (modules/devtools.py)
    maps container users onto.
"""

from decman.extras.users import User, UserManager

from modules import USER


def make_user_manager() -> UserManager:
    um = UserManager()
    um.add_user(
        User(
            username=USER,
            shell="/usr/bin/zsh",
            groups=("wheel", "input"),
        )
    )
    # Rootless Docker needs a subordinate uid/gid range in /etc/subuid and
    # /etc/subgid. useradd on Arch grants exactly this range to a new user
    # (SUB_UID_MIN/SUB_UID_COUNT in /etc/login.defs); declaring it makes the
    # requirement explicit. usermod --add-subuids is a no-op for a range the
    # user already owns, so this is safe on an existing system.
    um.add_subuids(USER, 100000, 165535)
    um.add_subgids(USER, 100000, 165535)
    return um
