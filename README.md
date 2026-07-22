# Meeting Recorder

独立的会议应用检测、麦克风监控和本地音频录制工程。

## 边界

- 迁入：`meeting_app_detector`、`microphone_monitor`、`audio_recorder`、
  `meeting_monitor_service`。
- 输出：标准音频文件和录制事件，供转写工程消费。
- 不迁入：Whisper 推理、LLM 纪要、媒体下载和平台账号自动化。
- 隐私：默认本地保存；录音前必须提供明确提示和用户授权。

当前状态为迁移基线；需要原源码补齐设备枚举、录音和系统检测实现。

运行状态命令：`meeting-recorder status`。
