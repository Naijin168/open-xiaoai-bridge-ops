async def before_wakeup(speaker, text, source, app):
    wake_words = ("小智", "小子", "小日")
    wake_actions = ("召唤", "打开", "进入", "唤醒")
    wake_greetings = ("你好小智", "你好小子", "你好小日")

    if source == "kws":
        if any(word in text for word in wake_words) or text in [
            "天猫精灵",
            "小度小度",
            "豆包豆包",
            "你好小爱",
        ]:
            return "xiaozhi"
        return None

    if source == "xiaoai" and (
        any(greeting in text for greeting in wake_greetings)
        or (any(word in text for word in wake_words) and any(action in text for action in wake_actions))
    ):
        if speaker:
            await speaker.abort_xiaoai()
        return "xiaozhi"

    return None


async def after_wakeup(speaker, source=None, session_key=None):
    if source == "xiaozhi":
        await speaker.play(text="已退出小智模式。")


APP_CONFIG = {
    "wakeup": {
        "keywords": [
            "你好小智",
            "召唤小智",
            "唤醒小智",
            "打开小智",
            "进入小智",
            "召唤小子",
            "唤醒小子",
            "打开小子",
            "进入小子",
            "召唤小日",
            "唤醒小日",
            "打开小日",
            "进入小日",
        ],
        "timeout": 20,
        "silence_timeout": 6,
        "after_tts_cooldown": 1.4,
        "max_preroll_seconds": 4,
        "response_timeout": 12,
        "before_wakeup": before_wakeup,
        "after_wakeup": after_wakeup,
    },
    "kws": {
        "keywords_score": 2.0,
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
    },
    "xiaozhi": {
        "OTA_URL": "https://api.tenclass.net/xiaozhi/ota/",
        "WEBSOCKET_URL": "wss://api.tenclass.net/xiaozhi/v1/",
        "WEBSOCKET_ACCESS_TOKEN": "",
        "DEVICE_ID": "REPLACE_WITH_DEVICE_ID",
        "VERIFICATION_CODE": "REPLACE_WITH_VERIFICATION_CODE",
    },
}
