"""
Database Configuration for Fee Management System
"""

import os

# Database Configuration
DATABASE_CONFIG = {
    'host': 'dpg-d31353d6ubrc73c1jfmg-a.oregon-postgres.render.com',
    'port': 5432,
    'database': 'vemu_fee',
    'username': 'vemu_fee_user',
    'password': 'SoaqripTGHMX16rb79Jyylq60CiF6Z1Z'
}

# Prefer SQLite locally or when psycopg2 isn't available; use env DATABASE_URL if provided
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SQLITE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'fee_management.db')}"

def _should_use_sqlite() -> bool:
    # Explicit opt-in via env
    if os.environ.get('USE_SQLITE', '').lower() in ('1', 'true', 'yes'):
        return True
    # If a database URL is explicitly provided, respect it
    if os.environ.get('DATABASE_URL'):
        return False
    # Try postgres if psycopg2 is present; otherwise fall back to sqlite
    try:
        import psycopg2  # type: ignore[import-not-found]
        _ = psycopg2  # silence linter unused
        return False
    except Exception:
        return True

DATABASE_URL = (
    os.environ.get('DATABASE_URL')
    or (
        DEFAULT_SQLITE_URL if _should_use_sqlite() else 
        f"postgresql://{DATABASE_CONFIG['username']}:{DATABASE_CONFIG['password']}@{DATABASE_CONFIG['host']}/{DATABASE_CONFIG['database']}"
    )
)

# Flask Configuration
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-here-change-in-production')
FLASK_ENV = os.environ.get('FLASK_ENV', 'development')

# Production settings
IS_PRODUCTION = FLASK_ENV == 'production'

# Print database connection info (for debugging)
def print_db_info():
    print("Database Configuration:")
    if DATABASE_URL.startswith('sqlite:///'):
        print(f"  Environment: {'Production' if IS_PRODUCTION else 'Development'}")
        print(f"  Using SQLite at: {DATABASE_URL}")
    elif IS_PRODUCTION:
        print(f"  Environment: Production")
        print(f"  URL: {DATABASE_URL[:50]}...")  # Show only first 50 chars for security
    else:
        print(f"  Environment: Development")
        print(f"  Host: {DATABASE_CONFIG['host']}")
        print(f"  Port: {DATABASE_CONFIG['port']}")
        print(f"  Database: {DATABASE_CONFIG['database']}")
        print(f"  Username: {DATABASE_CONFIG['username']}")
        print(f"  URL: {DATABASE_URL[:50]}...")  # Show only first 50 chars for security

if __name__ == "__main__":
    print_db_info()
