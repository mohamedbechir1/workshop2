import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen


def _dolibarr_request(endpoint: str, query: dict[str, int] | None = None) -> str:
    api_url = os.getenv("DOLIBARR_API_URL", "").strip().rstrip("/")
    api_key = os.getenv("DOLIBARR_API_KEY", "").strip()
    if not api_url or not api_key or api_key == "replace_with_your_dolibarr_api_key":
        raise RuntimeError(
            "Set DOLIBARR_API_URL and DOLIBARR_API_KEY in the project .env file."
        )

    parsed_url = urlsplit(api_url)
    if (
        parsed_url.scheme not in {"https", "http"}
        or not parsed_url.netloc
        or parsed_url.query
        or parsed_url.fragment
        or parsed_url.username
        or parsed_url.password
    ):
        raise ValueError(
            "DOLIBARR_API_URL must be an HTTP(S) API base URL without credentials, "
            "query parameters, or a fragment."
        )
    if parsed_url.scheme != "https" and parsed_url.hostname not in {
        "localhost",
        "127.0.0.1",
        "::1",
    }:
        raise ValueError("DOLIBARR_API_URL must use HTTPS.")

    url = f"{api_url}/{endpoint.lstrip('/')}"
    if query:
        url = f"{url}?{urlencode(query)}"
    request = Request(
        url,
        headers={"Accept": "application/json", "DOLAPIKEY": api_key},
    )

    try:
        with urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    except HTTPError as error:
        raise RuntimeError(
            f"Dolibarr returned HTTP {error.code}: {error.reason}."
        ) from error
    except URLError as error:
        raise RuntimeError("Could not connect to the Dolibarr API.") from error
    except TimeoutError as error:
        raise RuntimeError("The Dolibarr API request timed out.") from error


def read_tickets(limit: int = 20) -> str:
    """Read a limited list of Dolibarr tickets for diagnosis."""
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100.")
    response = _dolibarr_request("tickets", {"limit": limit})
    try:
        return json.dumps(json.loads(response), ensure_ascii=False)
    except json.JSONDecodeError as error:
        raise RuntimeError("Dolibarr returned an invalid JSON response.") from error


def get_ticket(ticket_id: int) -> str:
    """Read one Dolibarr ticket by its numeric ID."""
    if ticket_id < 1:
        raise ValueError("ticket_id must be a positive integer.")
    response = _dolibarr_request(f"tickets/{ticket_id}")
    try:
        return json.dumps(json.loads(response), ensure_ascii=False)
    except json.JSONDecodeError as error:
        raise RuntimeError("Dolibarr returned an invalid JSON response.") from error
