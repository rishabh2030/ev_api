"""
Configuration settings for the EV API Flask application.
This module provides environment-sensitive configuration management.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration class with common settings."""
    
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    HOST = os.environ.get('FLASK_HOST', '0.0.0.0')
    PORT = int(os.environ.get('FLASK_PORT', 5001))
    
    # MongoDB Configuration
    MONGODB_DB = os.environ.get('MONGODB_DB', 'ev')
    MONGODB_HOST = os.environ.get('MONGODB_HOST', 'mongodb+srv://r35711082:UTvrAUGKgEaQ4HwU@notedatabase.krv2m.mongodb.net')
    MONGODB_TLS = os.environ.get('MONGODB_TLS', 'True').lower() == 'true'
    MONGODB_TLS_ALLOW_INVALID_CERTIFICATES = os.environ.get('MONGODB_TLS_ALLOW_INVALID_CERTIFICATES', 'True').lower() == 'true'
    
    # CORS Configuration
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*')
    
    # Application Configuration
    APP_NAME = os.environ.get('APP_NAME', 'EV API')
    APP_VERSION = os.environ.get('APP_VERSION', '1.0.0')
    
    @classmethod
    def get_mongodb_config(cls):
        """Get MongoDB connection configuration as a dictionary."""
        return {
            'db': cls.MONGODB_DB,
            'host': cls.MONGODB_HOST,
            'tls': cls.MONGODB_TLS,
            'tlsAllowInvalidCertificates': cls.MONGODB_TLS_ALLOW_INVALID_CERTIFICATES
        }


class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
    FLASK_ENV = 'production'
    # Note: SECRET_KEY should be set via environment variable in production


class TestingConfig(Config):
    """Testing environment configuration."""
    DEBUG = True
    TESTING = True
    MONGODB_DB = os.environ.get('MONGODB_TEST_DB', 'ev_test')


# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config(env=None):
    """Get configuration class based on environment."""
    if env is None:
        env = os.environ.get('FLASK_ENV', 'development')
    return config.get(env, config['default'])
