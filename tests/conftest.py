"""
Shared pytest fixtures for JSSCAN testing infrastructure.

This module provides common fixtures used across unit and integration tests.
"""

import os
import tempfile
import pytest
from unittest.mock import Mock, MagicMock
from urllib.parse import urlparse


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield tmp_dir


@pytest.fixture
def sample_html():
    """Sample HTML content for testing URL extraction."""
    return """
    <html>
    <head>
        <script src="/static/js/main.js"></script>
        <link href="/assets/styles.css" rel="stylesheet">
        <script src="https://cdn.example.com/lib.js"></script>
    </head>
    <body>
        <a href="/api/users">Users API</a>
        <a href="https://external.com/data.json">External Data</a>
        <script>
            var apiUrl = "/api/v1/data";
            fetch("./config.json");
            window.location = "../admin/dashboard";
        </script>
    </body>
    </html>
    """


@pytest.fixture
def sample_javascript():
    """Sample JavaScript content for testing URL extraction."""
    return """
    // API endpoints
    const API_BASE = "https://api.example.com";
    const endpoints = {
        users: "/api/users",
        posts: "/api/posts.json",
        config: "./config/app.json"
    };
    
    fetch("/api/data").then(response => response.json());
    axios.get("https://external-api.com/data");
    
    // Relative paths
    import("../utils/helper.js");
    require("./modules/auth.js");
    """


@pytest.fixture
def mock_requests_response():
    """Mock requests response object."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.content = b"<html>Test content</html>"
    mock_response.headers = {"Content-Type": "text/html"}
    return mock_response


@pytest.fixture
def mock_requests_get(mock_requests_response):
    """Mock requests.get method."""
    with pytest.MonkeyPatch().context() as m:
        mock_get = Mock(return_value=mock_requests_response)
        m.setattr("requests.get", mock_get)
        yield mock_get


@pytest.fixture
def sample_urls():
    """Sample URLs for testing."""
    return [
        "https://example.com",
        "https://example.com/api/users",
        "https://example.com/static/js/main.js",
        "https://sub.example.com/data.json",
        "https://cdn.example.com/lib.js"
    ]


@pytest.fixture
def test_url():
    """Base test URL."""
    return "https://example.com"


@pytest.fixture
def mock_args():
    """Mock command line arguments."""
    mock_args = Mock()
    mock_args.url = "https://example.com"
    mock_args.cookie = None
    mock_args.outputurl = None
    mock_args.outputsubdomain = None
    mock_args.js = False
    mock_args.deep = None
    mock_args.all = False
    return mock_args


@pytest.fixture
def mock_beautifulsoup():
    """Mock BeautifulSoup parsing."""
    mock_soup = Mock()
    mock_script = Mock()
    mock_script.get_text.return_value = "console.log('/api/test');"
    mock_script.get.return_value = "/static/js/app.js"
    mock_soup.findAll.return_value = [mock_script]
    return mock_soup


@pytest.fixture
def temp_file():
    """Create a temporary file for tests."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as tmp_file:
        yield tmp_file.name
    os.unlink(tmp_file.name)


@pytest.fixture
def temp_excel_file():
    """Create a temporary Excel file path for testing output."""
    with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp_file:
        tmp_file.close()
        yield tmp_file.name
    try:
        os.unlink(tmp_file.name)
    except FileNotFoundError:
        pass


@pytest.fixture
def sample_config():
    """Sample configuration dictionary for testing."""
    return {
        "timeout": 5,
        "max_threads": 10,
        "user_agent": "TestAgent/1.0",
        "output_formats": ["txt", "xlsx", "json"]
    }


@pytest.fixture
def mock_urlparse_result():
    """Mock urlparse result."""
    result = Mock()
    result.scheme = "https"
    result.netloc = "example.com"
    result.path = "/api/data"
    result.params = ""
    result.query = "limit=10"
    result.fragment = ""
    return result


@pytest.fixture(autouse=True)
def disable_warnings():
    """Disable urllib3 warnings during tests."""
    import urllib3
    urllib3.disable_warnings()


@pytest.fixture
def mock_threading_lock():
    """Mock threading lock for testing concurrent operations."""
    return Mock()


@pytest.fixture
def sample_subdomains():
    """Sample subdomains for testing."""
    return [
        "www.example.com",
        "api.example.com",
        "cdn.example.com",
        "admin.example.com"
    ]


@pytest.fixture
def invalid_urls():
    """Sample invalid URLs for testing error handling."""
    return [
        "javascript:void(0)",
        "mailto:test@example.com", 
        "tel:+1234567890",
        "ftp://files.example.com",
        "data:text/plain;base64,SGVsbG8=",
        ""
    ]


@pytest.fixture
def mock_openpyxl_workbook():
    """Mock openpyxl Workbook for testing Excel operations."""
    mock_workbook = Mock()
    mock_worksheet = Mock()
    mock_workbook.active = mock_worksheet
    mock_worksheet.append = Mock()
    mock_workbook.save = Mock()
    return mock_workbook