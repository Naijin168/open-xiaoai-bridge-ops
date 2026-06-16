# open-xiaoai-bridge XiaoZhi Ops

This repository documents a practical migration and tuning path for running XiaoZhi AI on a XiaoAI speaker through `open-xiaoai-bridge`.

It is based on a real debugging session, but all private network details, device identifiers, credentials, and verification codes have been removed.

## What This Covers

- Migrating from the archived `idootop/open-xiaoai` XiaoZhi demo to `coderzc/open-xiaoai-bridge`.
- Making the speaker wake phrase `小爱同学，召唤小智` hand off to XiaoZhi reliably.
- Improving continuous conversation after XiaoZhi replies and tool calls.
- Avoiding normal XiaoAI commands pausing music playback.
- Handling stale XiaoZhi WebSocket sessions and long VAD preroll buffers.
- Keeping the bridge reachable by using a static LXC/container IP.

## Reference Topology

```text
XiaoAI speaker  --->  open-xiaoai client  --->  open-xiaoai-bridge  --->  XiaoZhi cloud
192.168.x.y          ws://BRIDGE_IP:4399       Docker/LXC host         wss://api.tenclass.net
```

Recommended rule: keep `BRIDGE_IP` static. The speaker client usually stores a fixed WebSocket URL and will not automatically follow DHCP changes.

## Key Fixes

- Route external wake phrases from XiaoAI into `WakeupSessionManager.wakeup(...)` instead of only suppressing XiaoAI.
- Add wake word aliases for common Mandarin recognition errors such as `小智`, `小子`, and `小日`.
- Play a short spoken wakeup prompt after stopping recording, then restart recording before listening.
- Do not stop speaker playback for ordinary XiaoAI wakeups unless an external XiaoZhi/OpenClaw/OpenAI session is actually active.
- Reconnect XiaoZhi before each listening turn to avoid stale WebSocket `1005` failures.
- Trim long speech preroll buffers so a noisy or stuck VAD buffer does not block recognition.
- Use response and silence timeouts so the state machine can recover when `tts_stop` is missed.

## Files

- `examples/config.example.py`: sanitized runtime tuning example.
- `docs/runbook.md`: deployment, verification, and recovery commands.
- `docs/tuning-guide.md`: wakeup, VAD, KWS, and conversation tuning notes.
- `docs/incident-log.md`: sanitized incident record from the debugging session.
- `SECURITY.md`: what not to publish.

## Upstream Projects

- `open-xiaoai`: https://github.com/idootop/open-xiaoai
- `open-xiaoai-bridge`: https://github.com/coderzc/open-xiaoai-bridge

This repository is an operations note set and does not vendor either upstream project.
