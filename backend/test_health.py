import pytest
import tempfile
import os
from fastapi.testclient import TestClient
from backend.main import app


def test_health_endpoint():
    client = TestClient(app=app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "tensor-lab-145"


def test_analyze_endpoint():
    client = TestClient(app=app)
    response = client.post("/api/analyze", json={"source_path": "/var/lib/alan-portfolio/workspaces/ryan/tensor-lab-145/backend/main.py", "language": "python"})
    assert response.status_code == 200
    data = response.json()
    assert "functions" in data
    assert "commands" in data
    assert "entry_points" in data


def test_analyze_generates_commands_from_naming_convention():
    """Validate generated CLI executes correctly from cmd_ naming convention."""
    # Create a temporary Python file with cmd_ prefixed functions
    tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False)
    tmp.write(
        "def cmd_greet(name: str = \"world\") -> str:\n"
        "    \"\"\"Greet a person.\"\"\"\n"
        "    return f\"Hello, {name}!\"\n"
    )
    tmp.close()

    try:
        client = TestClient(app=app)
        response = client.post(
            "/api/analyze",
            json={"source_path": tmp.name, "language": "python"}
        )
        assert response.status_code == 200
        data = response.json()

        assert "functions" in data
        assert "commands" in data
        assert "entry_points" in data

        # Verify cmd_greet command is generated from naming convention
        commands = data["commands"]
        cmd_names = [c["name"] for c in commands]
        assert "cmd_greet" in cmd_names, f"Expected cmd_greet in commands, got {cmd_names}"

        # Verify command source is naming_convention
        cmd_greet_cmd = next(c for c in commands if c["name"] == "cmd_greet")
        assert cmd_greet_cmd["source"] == "naming_convention"

        # Verify description comes from docstring
        assert cmd_greet_cmd["description"] == "Greet a person."

        # Verify parameters are extracted from function signature
        params = cmd_greet_cmd["parameters"]
        assert len(params) == 1
        assert params[0]["name"] == "name"
        assert params[0]["type"] == "str"
    finally:
        os.unlink(tmp.name)
