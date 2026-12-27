#!/usr/bin/env python3
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT / "plugins" / "enc_private" / "enc_private.plugin"
INDEX = ROOT / "extera-plugins.json"

data = PLUGIN.read_bytes()
index = {
    "schema": 1,
    "name": "ENC Private Plugin Repository",
    "description": "Experimental ENC message encryption plugin for AyuGram Full / exteraGram-compatible builds.",
    "author": "ENC plugin contributors",
    "homepage": "https://github.com/REPLACE_WITH_YOUR_USERNAME/enc-ayugram-plugin",
    "plugins": [{
        "id": "enc_private",
        "name": "ENC — Private Messages",
        "description": "Experimental ENC-prefixed message encryption and decryption.",
        "author": "ENC plugin contributors",
        "version": "0.2.0",
        "icon": "exteraPlugins/1",
        "app_version": ">=12.5.1",
        "sdk_version": ">=1.4.4.3",
        "category": ["chats", "privacy"],
        "file": "plugins/enc_private/enc_private.plugin",
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    }]
}
INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Updated extera-plugins.json")
