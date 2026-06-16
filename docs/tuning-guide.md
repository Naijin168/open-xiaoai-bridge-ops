# Tuning Guide

## Wakeup Routing

The XiaoAI-side ASR may recognize `小智` as `小子` or `小日`. Add those aliases only for wakeup phrases, not for every XiaoAI command.

Recommended wake phrases:

- `召唤小智`
- `唤醒小智`
- `进入小智`
- `你好小智`

## VAD And KWS

Fast but usable baseline:

```python
"kws": {
    "keywords_threshold": 0.18,
    "min_silence_duration": 500,
},
"vad": {
    "threshold": 0.07,
    "min_speech_duration": 180,
    "min_silence_duration": 450,
},
"audio_input": {
    "gain": 1.6,
}
```

If it false-triggers too often, raise `vad.threshold` to `0.08` or `0.09`.

If it starts listening too slowly, lower `vad.min_speech_duration` carefully. Values below `150` can be noisy on some speakers.

If it cuts speech too early, raise `vad.min_silence_duration` to `550` or `650`.

## Continuous Conversation

Recommended wakeup settings:

```python
"wakeup": {
    "timeout": 20,
    "silence_timeout": 6,
    "after_tts_cooldown": 1.4,
    "max_preroll_seconds": 4,
    "response_timeout": 12,
}
```

`after_tts_cooldown` prevents the next VAD round from recording XiaoZhi's own trailing speech. Increase it to `2.0` or `3.0` if XiaoZhi seems to answer itself.

`max_preroll_seconds` prevents large accumulated VAD buffers from being sent as one huge utterance. A log such as `Trim long speech preroll` means the guard is working.

`response_timeout` recovers from missed `tts_stop` events. Without it the session can remain stuck after a reply.

## Music Playback

Normal XiaoAI wakeups should not call `mphelper pause`. Only stop device playback when there is an active external session to interrupt.

Symptom of a bad interruption path:

```text
User: 小爱同学，降低音量
Result: volume changes, but music does not resume
```

Fix direction:

- Check whether `on_interrupt()` always stops device audio.
- Gate playback stopping behind an actual XiaoZhi/OpenClaw/OpenAI active session.
