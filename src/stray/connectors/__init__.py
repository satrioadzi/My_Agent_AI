"""Data source connectors for Deep Research."""

from stray.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from stray.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import stray.connectors.obsidian  # noqa: F401

try:
    import stray.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import stray.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import stray.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import stray.connectors.news_rss  # noqa: F401
except ImportError:
    pass
