import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config(object):
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'do-or-do-not-there-is-no-try'
    
    # Database configuration from environment variables
    # For SQLite: sqlite:///relative/path/to/db.sqlite or sqlite:////absolute/path/to/db.sqlite
    # For PostgreSQL: postgresql+pg8000://username:password@host:port/database
    DATABASE_URL = os.environ.get('DATABASE_URL')
    
    if not DATABASE_URL:
        # Check if individual components are provided for PostgreSQL or default to SQLite
        DB_USER = os.environ.get('DB_USER')
        DB_PASSWORD = os.environ.get('DB_PASSWORD')
        DB_HOST = os.environ.get('DB_HOST')
        DB_PORT = os.environ.get('DB_PORT')
        DB_NAME = os.environ.get('DB_NAME')
        
        if DB_HOST:
            # Build PostgreSQL connection string from individual environment variables
            if DB_PASSWORD:
                DATABASE_URL = f'postgresql+pg8000://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
            else:
                DATABASE_URL = f'postgresql+pg8000://{DB_USER}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        else:
            # Create data directory if it doesn't exist
            data_dir = os.path.join(os.path.dirname(basedir), 'data')
            if not os.path.exists(data_dir):
                os.makedirs(data_dir)
                
            # Default to SQLite if no DB_HOST is provided
            DATABASE_URL = os.environ.get('DATABASE_URL') or \
                'sqlite:///' + os.path.join(data_dir, 'app.db')

    else:
        # If DATABASE_URL is provided, ensure it uses pg8000 dialect for postgres
        if DATABASE_URL.startswith('postgresql://'):
            DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+pg8000://', 1)
        elif DATABASE_URL.startswith('postgres://'):
            DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql+pg8000://', 1)
    
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'