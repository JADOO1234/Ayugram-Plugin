# ENC AyuGram plugin repository

Experimental prototype for AyuGram Full / exteraGram-compatible plugin SDK.

## Install
1. Create a GitHub repository and upload the contents of this folder to its root.
2. In AyuGram's plugin catalog, add the repository URL:
   `https://github.com/OWNER/REPOSITORY`
3. Refresh the catalog and install **ENC — Private Messages**.
4. Open the plugin settings on BOTH devices and enter the same long random shared secret (at least 20 characters).
5. To encrypt a message, type `ENC> ` followed by the message.

## Important limitations
- This is an unverified prototype. It has not been tested on AyuGram 12.10.6.
- It does NOT add the requested composer ENC button or translucent decrypted marker.
- Incoming update mutation and Java crypto byte conversion require real-device testing.
- Do not use for sensitive messages until independently tested.
- Do not put the shared secret in this repository. A public Git repository exposes all committed source to anyone.
- Use a long random secret, not a name, phrase, or short password. Both devices must use exactly the same secret.

## Repository maintenance
`extera-plugins.json` contains the exact SHA-256 and file size for the plugin. If you edit the plugin file, regenerate the index:
`python build_index.py`

The GitHub Actions workflow regenerates the index after pushes to `main`.
