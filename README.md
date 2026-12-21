# claude-voice — VOICEVOX Nemo 版

## 何か

Claude Code や Codex CLI と、日本語の声でやり取りする道具です。本体の CLI は別途導入します。

## できること

マイクの声を文字にして会話へ送り、返答を読み上げます。キーで録音・送信する方法と、押さずに話す自動会話を選べます。確認画面では音声を届けない制限があり、複数の会話で音声を共有します。詳しい動作と制限は [利用手順](voice_claude/README.md) を参照してください。

## 動く環境

Windows 11 の Windows Terminal・PowerShell、Linux の X11 を対象にしています。Python は声用が **3.10**、聞き取り用が **3.13**。uv、再生用の ffmpeg、GitHub から取得する場合は Git も使います。

声は CPU で処理します。聞き取りは GPU を使う構成と、`--no-vram` で CPU を使う構成があります。`--low-vram` はこの版では既定と同じです。モデルや実行部品は同梱せず、準備時に取得します。空き容量の目安は約 9GB、GPU で聞き取るときの VRAM は約 1.2GB です。

## 入れ方

公開リポジトリを Git で取得するか、ZIP を新しいフォルダへ展開します。古い版への上書きでは不要なファイルが残るので、新しい場所を使ってください。直下に `bin` と `voice_claude` があることを確認します。

必要な道具を導入してから、Linux は `./bin/claude-voice --setup`、Windows は `.\bin\claude-voice.cmd --setup` で環境とモデルをそろえます。Windows の導入・PATH・確認方法は [Windows 手順書](voice_claude/Windows手順書.md)、保存先や設定は [利用手順](voice_claude/README.md) にあります。

## 使い方

`bin` を PATH に追加すると、次のコマンドで使えます。追加しない場合は上記の入口のパスで実行します。

```sh
claude-voice
claude-voice --auto
claude-voice --voice nemo-m1
claude-voice --no-vram
codex-voice
claude-voice --status
claude-voice --stop
```

話すキー、取消、読み上げの範囲、`--local`、Codex のフック許可は [詳しい利用手順](voice_claude/README.md) を参照してください。

## 声と使用条件

誰の声をどう集めたか、商用で使えるか、公開された説明では分からないことは [声と部品の出どころ](声と部品の出どころ.md) にまとめています。

声は **VOICEVOX Nemo** の9種類です。`nemo1`〜`nemo6` は女声1〜6、`nemo-m1`〜`nemo-m3` は男声1〜3。既定は `nemo6`、モデルは `n0.vvm` を共有します。利用時には「VOICEVOX Nemo」の表記が必要です。[Nemo 利用規約](https://voicevox.hiroshiba.jp/nemo/term/) には機械学習への利用禁止などの条件があります。

[音声モデルの TERMS.txt](https://github.com/VOICEVOX/voicevox_vvm/blob/main/TERMS.txt) と取得した ONNX Runtime の `TERMS.txt` も確認してください。モデルやランタイムの逆コンパイル・リバースエンジニアリング等にも制限があります。各規約の全文を優先してください。

聞き取りは Whisper、発話区間検出は Silero VAD を使います。学習元の説明は [Whisper のモデルカード](https://github.com/openai/whisper/blob/main/model-card.md)、[Silero VAD の配布元](https://github.com/snakers4/silero-vad)、[Nemo の説明](https://voicevox.hiroshiba.jp/nemo/) を参照し、利用目的と使用条件を確認してください。

## Windows の注意

Windows 11 と GTX 1650 (VRAM 4GB) のノートで、導入、Nemo の読み上げ、PyAV なしの聞き取り、二つの窓・同じ窓のタブの切替、録音中の表示を確かめました。聞き取りの VRAM は約 0.85GB、返事の最初の文が鳴り始めるまで 1〜4.5 秒 (文の長さによる) でした。**まだ確かめていないのは、Codex、確認の画面での守り (前の版では確認済み)、スマート アプリ コントロールがオンの場合です。**状態の確かめ方は [Windows 手順書](voice_claude/Windows手順書.md)、記録すべき項目は [Windows 検証](voice_claude/Windows検証_ClaudeCode向け.md) にあります。

## ライセンス

第三者の部品・モデルの条件と通知は [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) を参照してください。

ライセンス: [MPL-2.0](LICENSE)
