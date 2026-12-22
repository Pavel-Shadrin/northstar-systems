from packages.core.config import settings


def test_application_name():
    assert settings.app_name == "AI Data Platform"


def test_application_version():
    assert settings.app_version == "0.1.0"


def test_environment():
    assert settings.environment == "development"
