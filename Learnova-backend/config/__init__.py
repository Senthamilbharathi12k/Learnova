
import os

# Enable PyMySQL only when using local MySQL settings.
if os.getenv("DJANGO_SETTINGS_MODULE", "config.settings") == "config.settings":
    try:
        import pymysql

        pymysql.install_as_MySQLdb()
    except ImportError:
        pass
