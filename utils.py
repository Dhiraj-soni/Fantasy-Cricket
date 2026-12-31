import os
import shutil
import sys


def resource_path(relative_path):
    """Resolve path to a bundled resource (PyInstaller or source tree)."""
    if getattr(sys, "frozen", False):
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            candidate = os.path.join(meipass, relative_path)
            if os.path.exists(candidate):
                return candidate
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def get_database_path():
    """Return a shared, writable SQLite database path for the app."""
    app_data = os.getenv("LOCALAPPDATA") or os.path.expanduser("~")
    data_folder = os.path.join(app_data, "FantasyCricket")
    os.makedirs(data_folder, exist_ok=True)

    user_db = os.path.join(data_folder, "cricket.db")

    if not os.path.exists(user_db) or os.path.getsize(user_db) == 0:
        bundled_db = resource_path("cricket.db")
        if os.path.exists(bundled_db) and os.path.getsize(bundled_db) > 0:
            shutil.copy2(bundled_db, user_db)

    return user_db
