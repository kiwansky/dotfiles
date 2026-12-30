"""Bambu Studio for kyi-ws (NVIDIA GPU).

bambu-studio (AUR) is built from source against the system libraries. The
alternative, bambustudio-bin, repackages the upstream AppImage.

With the NVIDIA driver, WebKitGTK cannot allocate its DMA-BUF buffers
("Failed to create GBM buffer") and all web views (setup wizard, home page,
login) stay blank. The user desktop entry overrides the packaged one and
sets WEBKIT_DISABLE_DMABUF_RENDERER=1. This affects only the web views; the
3D view still renders on the GPU.
"""

from decman import File, Module
from decman.plugins import aur

from modules import HOME, USER, files_path


class BambuStudio(Module):

    def __init__(self):
        super().__init__(name="bambu-studio")

    @aur.packages
    def aur_packages(self) -> set[str]:
        return {"bambu-studio"}

    def files(self) -> dict[str, File]:
        return {
            f"{HOME}/.local/share/applications/BambuStudio.desktop": File(
                source_file=files_path("bambu-studio", "BambuStudio.desktop"),
                owner=USER,
            ),
        }
