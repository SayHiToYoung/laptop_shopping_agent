from laptop_shopping_agent.config import Settings


def test_settings_have_safe_development_defaults() -> None:
    settings = Settings()

    assert settings.app_name == "Laptop Shopping Agent"
    assert settings.environment == "development"
    assert settings.debug is False

