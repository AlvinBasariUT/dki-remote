"""Patch libs/hbb_common/src/config.rs with PT DKI branding, Rendezvous Server, and Public Key."""
import os
import re
import sys
from pathlib import Path

config_path = Path("libs/hbb_common/src/config.rs")
if not config_path.exists():
    print(f"ERROR: {config_path} not found (ensure submodules are checked out).", file=sys.stderr)
    sys.exit(1)

text = config_path.read_text(encoding="utf-8")

# 1. Replace APP_NAME default if present
app_name = os.environ.get("DKI_APP_NAME", "DKI Remote").strip()
if app_name:
    text_new = re.sub(
        r'(pub\s+const\s+APP_NAME\s*:\s*&str\s*=\s*)"[^"]*"',
        rf'\1"{app_name}"',
        text,
    )
    if text_new != text:
        print(f"Patched APP_NAME -> {app_name}")
        text = text_new

# 2. Replace RENDEZVOUS_SERVERS if provided
server = os.environ.get("DKI_RENDEZVOUS_SERVER", "").strip()
if server:
    text_new = re.sub(
        r'(pub\s+const\s+RENDEZVOUS_SERVERS\s*:\s*&\[&str\]\s*=\s*&\[)[^\]]*(\];)',
        rf'\1"{server}"\2',
        text,
        flags=re.DOTALL,
    )
    if text_new != text:
        print(f"Patched RENDEZVOUS_SERVERS -> {server}")
        text = text_new
    else:
        print("WARNING: RENDEZVOUS_SERVERS pattern not matched in config.rs")

# 3. Replace RS_PUB_KEY if provided
pub_key = os.environ.get("DKI_RS_PUB_KEY", "").strip()
if pub_key:
    text_new = re.sub(
        r'(pub\s+const\s+RS_PUB_KEY\s*:\s*&str\s*=\s*)"[^"]*"',
        rf'\1"{pub_key}"',
        text,
    )
    if text_new != text:
        print(f"Patched RS_PUB_KEY -> {pub_key[:12]}...")
        text = text_new
    else:
        print("WARNING: RS_PUB_KEY pattern not matched in config.rs")

config_path.write_text(text, encoding="utf-8")
print("Done patching libs/hbb_common/src/config.rs")
