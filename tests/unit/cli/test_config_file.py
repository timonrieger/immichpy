from pathlib import Path

import pytest

from immichpy.cli.config_file import ConfigFile, ConfigKeyError


class TestConfigFileGet:
    def test_get_missing_top_level(self, mock_config_path: Path):
        """Test that a missing file reads as empty and a missing key raises ConfigKeyError."""
        with pytest.raises(ConfigKeyError, match="no 'user' at the top level"):
            ConfigFile().get("user")
        assert not mock_config_path.exists()

    def test_get_through_value(self, mock_config_path: Path):
        """Test that descending into a non-table raises ConfigKeyError."""
        mock_config_path.parent.mkdir(parents=True)
        mock_config_path.write_text('[user]\nname = "John"')
        with pytest.raises(ConfigKeyError, match="'user.name' is not a table"):
            ConfigFile().get("user.name.first")


class TestConfigFileSet:
    def test_set_creates_file_and_sets_permissions(self, mock_config_path: Path):
        """Test that set writes the file with 0o600 permissions."""
        ConfigFile().set("key", "value")
        assert mock_config_path.read_text() == 'key = "value"\n'
        assert oct(mock_config_path.stat().st_mode)[-3:] == "600"

    def test_set_overwrite_keeps_siblings(self, mock_config_path: Path):
        """Test that overwriting a key keeps other keys in the table."""
        config = ConfigFile()
        config.set("user.name", "John")
        config.set("user.age", "30")
        config.set("user.name", "Jane")
        assert ConfigFile().get("user") == {"name": "Jane", "age": "30"}
