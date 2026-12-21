# 第三者の部品と使用条件

モデル・依存部品は同梱しません。--setup が以下の配布元から取得します。固定した配布物の一覧・ハッシュは voice_claude/assets.json と envs 以下の lock に記載しています。取得物に含まれるライセンスと第三者表示も確認してください。

|取得するもの|配布元|使用条件|
|---|---|---|
|n0.vvm|[VOICEVOX 音声モデル](https://github.com/VOICEVOX/voicevox_vvm)|モデル TERMS.txt と Nemo 利用規約|
|VOICEVOX Core Python wheel|[VOICEVOX Core](https://github.com/VOICEVOX/voicevox_core)|MIT、同梱表示も参照|
|VOICEVOX ONNX Runtime|[配布元](https://github.com/VOICEVOX/onnxruntime-builder)|取得物の TERMS.txt、third-party-notices.html|
|Open JTalk 辞書|[配布元](https://github.com/r9y9/open_jtalk)|辞書の COPYING（BSD 系の条件を含む）|
|Whisper large-v3-turbo と CPU 用 small|[変換モデル](https://huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo)、[small](https://huggingface.co/Systran/faster-whisper-small)|MIT、各モデルカードも参照|
|Silero VAD|[配布元](https://github.com/snakers4/silero-vad)|MIT|
|faster-whisper / CTranslate2 / numpy 等|PyPI（lock で固定）|MIT 等、各配布物のライセンス|
|PyTorch と CUDA 関連部品|PyPI / PyTorch 配布元|BSD 系および各 NVIDIA 部品の条件|

声は **VOICEVOX Nemo** の9種類（`nemo1`〜`nemo6`、`nemo-m1`〜`nemo-m3`）だけです。既定は `nemo6`、モデルは `n0.vvm` のみです。利用時には「VOICEVOX Nemo」の表記が必要です。

[Nemo 利用規約](https://voicevox.hiroshiba.jp/nemo/term/)、[音声モデルの TERMS.txt](https://github.com/VOICEVOX/voicevox_vvm/blob/main/TERMS.txt)、取得した VOICEVOX ONNX Runtime の `TERMS.txt` を確認してください。機械学習への利用は禁止です。モデル・ランタイムの逆コンパイル、リバースエンジニアリング等も禁止されています。各規約の全文を優先してください。

聞き取りは Whisper large-v3-turbo（MIT）、発話区間検出は Silero VAD（MIT）です。学習元の詳細は [Whisper の説明](https://github.com/openai/whisper/blob/main/model-card.md)、[Silero VAD の配布元](https://github.com/snakers4/silero-vad)、[VOICEVOX Nemo の説明](https://voicevox.hiroshiba.jp/nemo/) を参照してください。学習元に問題がないと保証するものではありません。会社で使う場合は、利用目的と各使用条件を確認し、使う側で判断してください。

PyAV は使用しません。再生用 ffmpeg は利用者が別途用意します。そのビルドの使用条件を確認してください。
