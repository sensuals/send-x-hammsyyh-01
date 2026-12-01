import os
import re

# Entry for "Send X to @hammsyyh_": the program writes the public X post
# link that carries the entry. POST_URL is set to the live post once it
# is published and verified; until then the program refuses to emit a
# placeholder so an unfinished entry can never pass a local test.
POST_URL = ""

POST_TEXT = (
    "Most AI-agent alpha on X is noise. @hammsyyh_ is signal: sharp, "
    "useful insight on AI agents, Web3 and crypto, minus the hype. "
    "Follow for the good stuff. PLAYCODE "
    "#AI #AIAgents #Web3 #Crypto"
)

REQUIRED_TAGS = ("#AI", "#AIAgents", "#Web3", "#Crypto")
MENTION = "@hammsyyh_"
URL_RE = re.compile(r"^https://x\.com/[A-Za-z0-9_]+/status/\d+$")
PLAYCODE_RE = re.compile(r"makefun-[a-z]+-[a-z]+-[a-z]+")


def validate(post_url, post_text):
    if not URL_RE.match(post_url):
        raise ValueError("POST_URL must be a public x.com status link")
    if MENTION not in post_text:
        raise ValueError("post text must carry the @hammsyyh_ mention")
    if not PLAYCODE_RE.search(post_text):
        raise ValueError("post text must carry a verified play code")
    for tag in REQUIRED_TAGS:
        if tag not in post_text:
            raise ValueError(f"post text must carry {tag}")


def main():
    validate(POST_URL, POST_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POST_URL)


if __name__ == "__main__":
    main()
