"""
Bridge script to run Python classification and reply generation from Node/Express.
Reads JSON from stdin with {"complaint": "..."} and writes JSON response.
"""
import json
import sys
from classify import classify_into_categories
from reply import generate_reply


def main():
    try:
        payload = json.load(sys.stdin)
        complaint = payload.get("complaint", "").strip()
        if not complaint:
            raise ValueError("Complaint text is required.")

        categories = classify_into_categories(complaint)
        reply_text = generate_reply(complaint, categories)

        response = {
            "success": True,
            "categories": categories,
            "reply": reply_text,
        }
    except Exception as exc:
        response = {
            "success": False,
            "error": str(exc),
        }

    json.dump(response, sys.stdout)


if __name__ == "__main__":
    main()



