# Sanitized Incident Log

## Migration

The original setup used the archived `idootop/open-xiaoai` XiaoZhi demo. It worked for short turns, but continuous conversation was unstable after multi-part XiaoZhi replies and tool calls such as weather or Home Assistant actions.

The setup was migrated to `coderzc/open-xiaoai-bridge` while keeping the old container stopped for rollback.

## Wakeup Did Not Enter XiaoZhi

Symptom:

```text
小爱同学，召唤小智
```

The speaker acknowledged the command, but XiaoZhi did not speak or start listening.

Cause:

The XiaoAI command suppression path stopped XiaoAI's current dialog but did not route the recognized external wake phrase into the XiaoZhi wakeup session.

Fix:

External wake phrases should call the wakeup manager and return `xiaozhi` from `before_wakeup`.

## Wakeup Prompt Was Not Audible

Symptom:

The bridge logged a wakeup prompt such as `在呢，想问什么？`, but the speaker did not play it.

Cause:

The prompt was played too close to recording/playback reset operations.

Fix:

Stop recording, wait briefly, play the spoken prompt, wait briefly, then restart recording.

## Continuous Conversation Stopped After Reply

Symptom:

XiaoZhi replied once or twice, then stopped detecting the next user turn.

Causes observed:

- Missed `tts_stop` event.
- Stale XiaoZhi WebSocket connection.
- VAD buffer growing too large before speech was sent.

Fixes:

- Add a response timeout after `stop_listening`.
- Refresh the XiaoZhi connection before each listening turn.
- Trim long speech preroll buffers before sending audio.

## XiaoAI Music Did Not Resume

Symptom:

Music was playing. After `小爱同学，降低音量`, volume changed but music stayed paused.

Cause:

The bridge treated every XiaoAI wakeup as an interruption and stopped speaker playback.

Fix:

Only stop playback when there is an active external conversation session. Normal XiaoAI commands should continue through the native XiaoAI flow.

## Bridge Appeared Down After Reboot

Symptom:

The speaker client kept trying to connect to the old bridge WebSocket address and XiaoZhi appeared down.

Cause:

The bridge LXC/container used DHCP and received a different IP after reboot, while the speaker client still stored the old fixed WebSocket URL.

Fix:

Assign a static IP to the bridge host and restart the speaker client.
