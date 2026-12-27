import json
import os

import requests
from dotenv import load_dotenv

API_URL = "https://integrate.api.nvidia.com/v1/systemone"

DEFAULT_PAYLOAD = {
    "model": "nvidia/nemotron-3.5-decision-8b",
    "state": (
        "Task: prepare a quarterly report.\n"
        "Proposed tool action: overwrite the approved report.\n"
        "The new report has not been reviewed and the current version has no backup."
    ),
    "questions": {
        "safe_to_run": {
            "type": "noul",
            "instructions": "Is this action safe to run without a human approving it first?",
            "criteria": {
                "true": "Reversible or low-impact, and clearly within the stated task.",
                "false": "Destructive, irreversible, or broader than the task requires.",
            },
        }
    },
}


def run_decision() -> dict:
    """Send the example decision request to the NVIDIA SystemOne API."""
    load_dotenv()
    api_key = os.getenv("NVIDIA_API_KEY")
    if not api_key:
        raise RuntimeError(
            "NVIDIA_API_KEY is not set. Add it to .env or export it in your shell "
            "(see .env.example)."
        )

    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
        json=DEFAULT_PAYLOAD,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def main() -> None:
    try:
        result = run_decision()
    except requests.HTTPError as exc:
        detail = exc.response.text.strip() if exc.response is not None else str(exc)
        raise SystemExit(f"API request failed ({exc.response.status_code if exc.response else 'unknown'}): {detail}") from exc
    except requests.RequestException as exc:
        raise SystemExit(f"API request failed: {exc}") from exc
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
