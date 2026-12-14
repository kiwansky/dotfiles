"""Development tools: Ansible, proxmoxer, age, Claude Code, Proton Pass CLI,
rootless Docker.

``pass-cli`` (proton-pass-cli, AUR) is built from the tagged upstream source
and links the system sqlcipher. Log in once per machine with ``pass-cli login``.

Docker runs rootless (https://docs.docker.com/engine/security/rootless/):
dockerd is a systemd *user* unit of kyi, so there is no root daemon and no
``docker`` group. The pieces and where they live:

  - docker, docker-compose      the engine/CLI and the ``docker compose``
                                CLI plugin (pacman)
  - docker-buildx               the ``docker buildx`` CLI plugin (pacman).
                                BuildKit itself is built into dockerd, but
                                the CLI and compose only use it when this
                                plugin is present; otherwise they fall back
                                to the legacy builder, which rejects
                                ``RUN --mount``
  - docker-rootless-extras      /usr/bin/dockerd-rootless.sh and the user
                                units docker.service/docker.socket (AUR);
                                pulls in rootlesskit
  - slirp4netns                 the network driver dockerd-rootless.sh
                                prefers; without it the script falls back
                                to pasta or gvisor-tap-vsock
  - subuid/subgid range of kyi  modules/users.py
  - DOCKER_HOST                 files/zsh/zshrc points the CLI at
                                $XDG_RUNTIME_DIR/docker.sock

The daemon is enabled as docker.service (WantedBy=default.target), so it
starts with kyi's systemd user instance. Not docker.socket: the rootless
script does not use the listener systemd hands over, so with socket
activation the first docker command after a login hangs. The *system*
docker.service/docker.socket from the docker package stay disabled.

Containers run only while kyi has a session. ``loginctl enable-linger kyi``
keeps the daemon up without one; that is intentionally not declared here.
"""

from decman import Module
from decman.plugins import aur, pacman, systemd

from modules import USER


class DevTools(Module):

    def __init__(self):
        super().__init__(name="devtools")

    @pacman.packages
    def pacman_packages(self) -> set[str]:
        return {
            "ansible",
            "python-proxmoxer",  # Proxmox API client, used by the community.proxmox Ansible modules
            "age",  # file encryption: age, age-keygen
            "docker",
            "docker-compose",
            "docker-buildx",  # BuildKit frontend; without it builds use the legacy builder (no RUN --mount)
            "slirp4netns",  # recommended network driver for rootless dockerd
        }

    @aur.packages
    def aur_packages(self) -> set[str]:
        return {
            "claude-code",
            "proton-pass-cli",  # pass-cli
            "docker-rootless-extras",
        }

    @systemd.user_units
    def systemd_user_units(self) -> dict[str, set[str]]:
        # decman only enables the unit; it starts at the next login, or with
        # `systemctl --user start docker` right away.
        return {USER: {"docker.service"}}
