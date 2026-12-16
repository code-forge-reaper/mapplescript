from typing import Any


def json2md(data: Any, level: int = 1) -> str:
    """Convert JSON-compatible Python data structures into Markdown."""
    if isinstance(data, dict):
        lines = []
        for key, value in data.items():
            heading = "#" * min(level, 6)
            if isinstance(value, (dict, list)) and value:
                lines.append(f"{heading} {key}\n\n{json2md(value, level + 1)}")
            else:
                lines.append(f"- **{key}**: {value}")
        return "\n".join(lines)

    if isinstance(data, list):
        if not data:
            return ""
        # Render uniform lists of flat dicts as a Markdown table
        if all(isinstance(item, dict) for item in data):
            headers = list(dict.fromkeys(k for row in data for k in row.keys()))
            is_flat = all(
                not isinstance(row.get(h), (dict, list))
                for row in data
                for h in headers
            )
            if headers and is_flat:
                header_row = "| " + " | ".join(headers) + " |"
                sep_row = "| " + " | ".join("---" for _ in headers) + " |"
                body_rows = [
                    "| "
                    + " | ".join(
                        str(row.get(h, "")).replace("\n", " ") for h in headers
                    )
                    + " |"
                    for row in data
                ]
                return "\n".join([header_row, sep_row, *body_rows])

        # Render standard or nested lists as bullet points
        lines = []
        for item in data:
            if isinstance(item, (dict, list)):
                nested = json2md(item, level + 1).replace("\n", "\n  ")
                lines.append(f"- \n  {nested}")
            else:
                lines.append(f"- {item}")
        return "\n".join(lines)

    return str(data)


if __name__ == "__main__":
    sample = {
        "Project": "Mapple",
        "Version": "0.1.0",
        "Contributors": [
            {"Name": "Alice", "Role": "Core"},
            {"Name": "Bob", "Role": "Docs"},
        ],
        "Tags": ["parser", "lightweight"],
    }

    print(json2md(sample))
