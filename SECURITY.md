# Security Notes

Do not publish real values for:

- Proxmox password or SSH password.
- XiaoAI speaker SSH password.
- Home network IP addresses if you do not want your LAN topology public.
- Device MAC addresses.
- XiaoZhi `DEVICE_ID` and `VERIFICATION_CODE`.
- WebSocket access tokens.
- Home Assistant tokens, entity names, or automation details.
- OpenAI, Doubao, OpenClaw, or other API keys.

Before publishing logs, replace values with placeholders such as:

- `PVE_HOST`
- `LXC_ID`
- `BRIDGE_IP`
- `SPEAKER_IP`
- `DEVICE_ID`
- `VERIFICATION_CODE`
- `TOKEN`

If a secret was already committed to a public repository, rotate it. Editing the latest file is not enough because Git history may still contain the value.
