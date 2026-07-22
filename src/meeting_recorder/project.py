"""这个文件记录会议录音工程的范围。"""

PROJECT = {
    "name": "会议监测与录音",
    "capabilities": ["会议应用检测", "麦克风监控", "系统音频录制", "录制事件输出"],
    "source_modules": [
        "toolbox.core.monitor.meeting_app_detector",
        "toolbox.core.monitor.microphone_monitor",
        "toolbox.core.recording.audio_recorder",
        "toolbox.app.services.meeting_monitor_service",
    ],
    "excluded": ["语音转写", "LLM 纪要", "媒体下载", "平台自动化"],
}
