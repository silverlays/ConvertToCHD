from pathlib import Path
import sys

APP_NAME = "ConvertToCHD"
APP_VERSION = (1, 0, 0)
APP_ORGANIZATION = "INFORLAC"

APP_ROOT_PATH = (
    Path(".")
    if not hasattr(sys.modules[__name__], "__compiled__")
    else Path(sys.argv[0])
)
