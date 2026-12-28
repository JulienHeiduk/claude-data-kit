#!/usr/bin/env python
"""Validate a tutorial's publication folder before it is reviewed or published.

Usage: python .claude/scripts/check-publication.py <tutorial>/publication

Prints one line per problem. Exits with 1 if there is at least one error;
warnings alone exit with 0. The format is described in
.claude/references/social.md.
"""
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

TWEET_LIMIT = 280
LINKEDIN_LIMIT = 3000
URL_WEIGHT = 23
FRONT_MATTER_KEYS = ("title", "date", "draft", "tags", "summary")

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
URL = re.compile(r"https?://\S*[^\s.,;:!?)\]'\"]")
SEPARATOR = re.compile(r"^---[ \t]*$", re.MULTILINE)
CODE = re.compile(r"^```.*?^```[^\n]*$|`[^`\n]+`", re.MULTILINE | re.DOTALL)
LINK = re.compile(r"(!?)\[[^\]]*\]\(\s*<?([^)\s>]+)")
# Code points that X counts as one character. All others count as two.
SINGLE_WEIGHT = ((0, 4351), (8192, 8205), (8208, 8223), (8242, 8247))


def tweet_length(text: str) -> int:
    """Return the length of a tweet as X counts it.

    Emoji made of several code points are counted per code point, so the
    result can be slightly too high for them, never too low.
    """
    text = unicodedata.normalize("NFC", text)
    urls = len(URL.findall(text))
    rest = URL.sub("", text)
    return urls * URL_WEIGHT + sum(
        1 if any(low <= ord(char) <= high for low, high in SINGLE_WEIGHT) else 2
        for char in rest
    )


def check_json(folder: Path, errors: list[str], warnings: list[str]) -> None:
    """Check publication.json and its consistency with image.png."""
    path = folder / "publication.json"
    if not path.is_file():
        errors.append("publication.json: missing")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        errors.append(f"publication.json: invalid JSON ({exc})")
        return
    if not isinstance(data, dict):
        errors.append("publication.json: must be a JSON object")
        return

    slug = data.get("slug")
    if not isinstance(slug, str) or not SLUG.fullmatch(slug):
        errors.append("publication.json: slug must be lowercase kebab-case")

    try:
        due = datetime.fromisoformat(data.get("schedule_at"))
    except (TypeError, ValueError):
        errors.append("publication.json: schedule_at must be an ISO 8601 date")
    else:
        if due.tzinfo is None:
            errors.append("publication.json: schedule_at needs a UTC offset")
        elif due <= datetime.now(timezone.utc):
            warnings.append("publication.json: schedule_at is in the past")

    alt = data.get("image_alt")
    has_alt = isinstance(alt, str) and bool(alt.strip())
    if (folder / "image.png").is_file() and not has_alt:
        errors.append("publication.json: image_alt is required with image.png")


def read_text(folder: Path, name: str, errors: list[str]) -> str:
    """Return the stripped content of a file, reporting it if missing or empty."""
    path = folder / name
    if not path.is_file():
        errors.append(f"{name}: missing")
        return ""
    try:
        text = path.read_text(encoding="utf-8").strip()
    except UnicodeDecodeError:
        errors.append(f"{name}: not valid UTF-8")
        return ""
    if not text:
        errors.append(f"{name}: empty")
    return text


def check_article(folder: Path, text: str, errors: list[str]) -> None:
    """Check the article's front matter, images and relative links."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if not match:
        errors.append("article.md: missing front matter or body")
        return
    front, body = match.groups()
    for key in FRONT_MATTER_KEYS:
        if not re.search(rf"^{key}:\s*\S", front, re.MULTILINE):
            errors.append(f"article.md: front matter has no {key}")
    if re.search(r"^draft:\s*true", front, re.MULTILINE):
        errors.append("article.md: draft must be false")

    for bang, target in LINK.findall(CODE.sub("", body)):
        if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.IGNORECASE):
            continue
        if not bang:
            errors.append(f"article.md: relative link {ascii(target)}, use a full URL")
        elif not target.lower().endswith(".png"):
            errors.append(f"article.md: image {ascii(target)} is not a PNG")
        elif not (folder / target).is_file():
            errors.append(f"article.md: image {ascii(target)} not found")


def main() -> int:
    """Run every check and return the exit code."""
    if len(sys.argv) != 2:
        print("Usage: check-publication.py <tutorial>/publication")
        return 2
    folder = Path(sys.argv[1])
    if not folder.is_dir():
        print(f"ERROR {ascii(str(folder))}: not a folder")
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    check_json(folder, errors, warnings)

    linkedin = read_text(folder, "linkedin.md", errors)
    if linkedin:
        # LinkedIn counts UTF-16 code units, so most emoji count as two.
        length = len(linkedin.encode("utf-16-le")) // 2
        print(f"linkedin.md: {length}/{LINKEDIN_LIMIT}")
        if length > LINKEDIN_LIMIT:
            errors.append(f"linkedin.md: {length} characters, limit {LINKEDIN_LIMIT}")

    thread = read_text(folder, "x.md", errors)
    if thread:
        for number, tweet in enumerate(SEPARATOR.split(thread), start=1):
            length = tweet_length(tweet.strip())
            print(f"x.md tweet {number}: {length}/{TWEET_LIMIT}")
            if not length:
                errors.append(f"x.md: tweet {number} is empty")
            elif length > TWEET_LIMIT:
                errors.append(f"x.md: tweet {number} is {length} characters, limit {TWEET_LIMIT}")

    article = read_text(folder, "article.md", errors)
    if article:
        check_article(folder, article, errors)

    for warning in warnings:
        print(f"WARNING {warning}")
    for error in errors:
        print(f"ERROR {error}")
    if not errors:
        print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
