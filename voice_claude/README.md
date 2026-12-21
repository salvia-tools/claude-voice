# claude-voice — Claude Code と声で話す

`claude-voice` 一つで、Claude Code・読み上げ・マイクを起動します。選んだモデルの取得と検査が済むと Claude の画面が開き、準備後に「音声の準備ができました。」と一度だけ読み上げます。音声用の黒い窓は出しません。

Windows の Nemo・窓とタブの切替・Codex・PyAV なしの聞き取りは実機での確認が必要です。Linux 上の代役を使う試験と実機の確認は区別します。必要な実行環境が無い場合は、確認して固定版のパッケージを導入します。

## Windows と Linux の使い方

| 操作 | Windows 11／Windows Terminal・PowerShell | Ubuntu 22.04／X11 |
|---|---|---|
| 起動 | `claude-voice.cmd`（パスが通っていれば `claude-voice`） | `claude-voice` |
| 自動会話 | `claude-voice --auto` | 同左 |
| 声を選ぶ | `claude-voice --voice nemo1 --speed 1.1` | 同左 |
| 返答を詳しく読む（表とコードは飛ばす） | `claude-voice --detail` | 同左 |
| 男声に変える | `claude-voice --voice nemo-m1` | 同左 |
| 既定と同じ（声は常に CPU） | `claude-voice --low-vram` | 同左 |
| VRAM を使わない（音声入力も CPU） | `claude-voice --no-vram` | 同左 |
| 読み上げだけ | `claude-voice --no-mic` | 同左 |
| マイクだけ | `claude-voice --no-speak` | 同左 |
| 話す・送る | Win+Z。登録できなければ Ctrl+Alt+Z | Super+Z |
| 取消 | Win+X。登録できなければ Ctrl+Alt+X | Super+X |
| 状態・実際のキー | `claude-voice --status` | 同左 |
| 音声を停止 | `claude-voice --stop` | 同左 |
| 説明 | `claude-voice --help` | 同左 |

通常は話すキーを一度押して録音し、もう一度押して送ります。`--auto` は声で録音を始め、1.2秒の無音で送ります。言いかけはさらに2秒待ち、続きとつなぎます。自動会話中の話すキーはマイクの停止・再開です。読み上げ中も0.5秒話すと割り込めます。

Linux のショートカットは既存の GNOME 設定でシグナルを送る方式です。GNOME 用の設定スクリプトは同梱していません。ショートカットが未設定の場合は、マイクの端末でスペースによる録音・送信と `x` による取消を使うか、`--auto` を使ってください。起動時には GNOME の設定を変更しません。X11 が対象です。

マイクを手で起動する場合は `python3 mic_stt.py --talk`、自動会話は `python3 mic_stt.py --talk --auto`。Windows は `python3 mic_stt.py --talk --key ctrl+alt+z --cancel-key ctrl+alt+x` でキーを変更できます。Linux でこれらを指定すると GNOME 設定用の案内を表示します。マイクの端末内ではスペース・`x`・`q` も使えます。

`--voice` の既定は `nemo6`、`--speed` は `1.0`（0.5〜2.0）。声の一覧は `--voices` で確認できます。`--voice-line` は末尾の `【声】` を読み、指定しなければ日本語の途中の一言・返答の最初の段落・最後の質問を読みます。それ以外の引数は Claude に渡します。`-p`／`--print`、`--version`、管理用のサブコマンドでは音声を起動しません。Claude 自体の説明は `claude --help` です。

## ローカル LLM と話す

`claude-voice --local` で、手元のモデルにつないだ Claude Code と話せます。接続先のモデルや起動役は別途用意します。モデルは `--local-model 名前` で選べます。

- 音声を先に準備してから、ローカル LLM を起動します。LLM は空いている VRAM をほとんど使うので、逆の順番だと音声を載せられません。
- 中国語の混じった文は声にせず、「返事に中国語が混じったので、その部分は読みません」と一度だけ知らせます。画面にはそのまま出ます (`foreign.py`。この扱いは `--local` でなくても同じです)。
- 起動役は同梱していません。設定ファイルの `local_command` に、別途導入した起動役の場所を書いてください。「モデル名 -- claude の引数」の形で呼びます。Windows 用の起動役はまだありません。

## 確認の画面を守る動作

確認中は声を入力欄に届けません。声で危険な操作を許可しないため、画面で答えてください。

- 確認は道具名と入力のハッシュを鍵に、一件ずつ記録します。別の道具が終わっても消しません。
- Linux は、一回の読み取り全体が Enter・単独の Esc・数字一文字・`y`・`n` のときだけ、最も古い道具の許可待ちを一件消します。矢印や複数文字では消しません。
- 質問・計画の確認・外部からの質問は、キーでは消さず、対応する完了イベントで消します。確認通知でも印を作り、重複させません。
- **Windows は利用者のキーを見られません。許可待ちの印は対応する完了イベント、または Stop・StopFailure・UserPromptSubmit・Interrupt で消します。許可した後の長い処理中も声を届けられない場合があります。入力を控える動作です。** 道具の情報がない通知の印は、全消去イベントまで残ります。
- 起動してから会話が始まるまで (フォルダの信頼確認など) も届けません。
- `/model` のように利用者が開いた選択画面は見分けられません。選択中は話しかけないでください。
- 印を読めない場合も届けません。貼り付けの直前と、0.15秒後の Enter の直前に確認します。
- Linux は利用者の最後のキーから1.5秒待ちます。フォーカス・マウス通知・端末応答は入力中と数えません。4秒で入力できなければ取り消し、送信側は最大6秒待ちます。
- Windows は最終操作時刻と前面ウィンドウから入力中かを推定します。Windows Terminal の擬似コンソールなど、同じウィンドウか判定できない場合はこの待ちを省略します。確認の印による制限は常に働きます。
- 入力中・時間切れなら「文字を打っている途中だったので、今の言葉は届けていません。」と読み上げます。届かなかった文は Claude 側の画面とマイクのログに残します。

## 共有と終了

二つ以上の `claude-voice` は音声を共有し、最後の一つが終わると、自動起動したものを正常終了させます。読み上げが所有する VOICEVOX サーバーも終了処理で止めます。10秒で終了しなければ強制終了します。先に手で起動してあった音声は再利用し、通常の終了時には止めません。`--stop` は手で起動した音声も停止対象にします。

`--keep` は終了後も音声を残します。後で通常の `claude-voice` を起動すると残った音声を引き継ぎ、その最後の終了時に止めます。起動元が強制終了した場合も次の起動で引き継ぎます。死んだ利用者ＰＩＤは共有数に含めません。

Windows は録音開始時の前面ウィンドウを調べ、同じウィンドウ内のタブは一時的なタイトルの印で選択先を判別します。判別できなければ従来の送り先を使います。録音の途中で切り替えても、その録音の送り先は変えません。Linux は最後にキーを打った会話へ切り替えます。選択中の会話が終わると残った会話へ戻ります。Windows の窓・タブの判別とタイトルの復元は実機検証項目です。

読み上げの停止要求には会話の所有者を付けます。キーボードで送信したときは、その会話の読み上げだけを止め、ほかの会話で鳴っている声は最後まで読みます。**話すキーを押したときは、どの会話の声も止めます**（声が録音に混ざらないようにするため）。Windows の実機で、この二つの動きを確かめています。

先に起動した音声の声・速度・録音方式を使い続けるので、変更したい場合は終了後に `--stop` してから起動してください。

## 設定ファイルとログ

| 種類 | Windows | Linux |
|---|---|---|
| 任意の設定 | `%APPDATA%\claude-voice\config.json` | `~/.config/claude-voice/config.json` |
| 実行時ファイル・ログ | `%LOCALAPPDATA%\claude-voice` | `$XDG_RUNTIME_DIR`。未設定なら `~/.local/state/claude-voice` |

設定ファイルがなくても動きます。コマンドの指定を優先します。

```json
{
  "voice": "nemo6",
  "speed": 1.0,
  "auto": false,
  "low_vram": false,
  "no_vram": false,
  "detail": false,
  "no_mic": false,
  "no_speak": false,
  "keep": false,
  "voice_line": false
}
```

ログは `clip_tts.log`・`mic_stt.log`、フックの失敗は `claude-voice.log`。自動で音声を起動するたびにログを作り直し、前回分を `.log.1` として一世代残します。起動に失敗した場合は、可能なら声で知らせ、Claude 終了後に一行で該当ログの場所を表示します。Windows で相談するときは、この三つのログと `claude-voice --status` の結果を Claude に見せてください。認証用の `token` を含む実行時の JSON ファイルは不要です。

音声用 Python は `STT_VENV_PYTHON`、読み上げ用は `CLIP_TTS_PYTHON` で明示できます。未指定の場合、読み上げは既存の環境検出、マイクは既存の `.venv` 検出を利用します。

## Windows で最初に確かめる手順

初めての Windows に入れるところからは `Windows手順書.md` (スマート アプリ コントロールの制約も記載)。

1. PowerShell で `bin\claude-voice.cmd --help`。日本語の説明と話すキーが出て、音声も Claude も起動しなければ成功です。
2. `bin\claude-voice.cmd --version`。Claude の版だけが出れば成功です。
3. `bin\claude-voice.cmd`。必要なモデルを前面で準備してから Claude の画面が開き、準備後に一度だけ声が鳴り、黒い窓が増えなければ成功です。別の PowerShell で `--status` を使うと準備状態・実際のキー・ログの場所を確認できます。
4. 表示された話すキーを押し「日本語と絵文字について教えて」と話して、もう一度押します。一行の入力として届き、返答が読まれれば成功です。取消キーも確認します。
5. Claude に通常の許可確認や質問を出させ、その画面中に話します。入力されず「確認待ち」と聞こえれば成功です。画面で答え、道具の完了後には再び声が届くことを確かめます。
6. 二つ目を起動し、一つ目を終了しても音声が使えること、最後を終了すると `--status` が停止中になることを確認します。その後 `--auto` でも録音・取消・停止／再開を試します。

## 実装と資料

`ipc.py` が両ＯＳ共通の `127.0.0.1` の空きポートと合い言葉を使います。受け口のファイルは `{port, token, pid}`。Linux は0600、一時ファイルから置き換え、Windows の共有違反は短く再試行します。認証なし・不一致は何もせず切断し、受信上限64KB・一要求の受信期限1秒です。

`launch.py` が実行中の Python と実際の `hook.py` の場所から設定を作ります。フックは実行ファイルと引数配列で渡すため、Git Bash／PowerShell の引用の違いに依存しません。ひな形の `settings.json` 単体では起動しません。検証時の Claude Code 2.1.347 のヘルプには `--append-system-prompt[-file]` があり、対応版では指示をファイルで渡します。古い `.cmd` 版では改行を一行にした引数へ戻します。

Linux は `pty_bridge.py`、Windows は `win_bridge.py` が Claude を子として起動します。Windows の入力は `CONIN$` と `WriteConsoleInputW` に限定し、端末設定は変更しません。途中の一言は、フックに届かない `narration` に限り `watch.py` が会話記録から補います。

確認した一次資料: [Claude Code のフック仕様](https://code.claude.com/docs/en/hooks#command-hook-fields)、[コンソール入力](https://learn.microsoft.com/en-us/windows/console/writeconsoleinput)、[ホットキー登録](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-registerhotkey)、[擬似コンソールのウィンドウ](https://learn.microsoft.com/en-us/windows/console/getconsolewindow)。

実行時のファイルの場所は、両 OS とも環境変数 `CLAUDE_VOICE_RUNTIME` があれば最優先でそのフォルダを使います。

`services.json` の所有 PID は作成時刻も照合します。旧形式の記録は自動停止に使わず、更新直後の旧係は明示的な `--stop` で従来どおり PID から停止できます。

## 試験

モデル・GPU・既存プロセスを使わず、一時フォルダで検証します。

```bash
python3 -m py_compile mic_stt.py clip_tts.py voice_claude/*.py
python3 voice_claude/test_ipc.py
python3 voice_claude/test_windows.py
python3 voice_claude/test_ear.py
python3 voice_claude/test_voice_claude.py
python3 test_tts_readings.py
python3 test_stt_dictionary.py
```

`test_windows.py` は `test_launch.py` の偽プロセスによる新規起動・既存利用・共有・終了・起動失敗・引き継ぎ・非会話の試験も含みます。実通信を禁止する実行環境では、実際に受け口を開く試験を理由付きでスキップします。認証、受信上限、同時要求、Windows ＡＰＩ、疑似端末の入力制限、共有管理は代役も使って検証します。

## Codex CLI と声で話す

`codex-voice`（Windows は `codex-voice.cmd`）、または `claude-voice --codex` で起動します。`codex-voice --auto`、`codex-voice --voice nemo-m1`、`codex-voice --low-vram`、`codex-voice --no-vram`、`codex-voice --detail` も使えます。`--no-mic`・`--no-speak`・`--keep`・`--status`・`--stop`・`--voices`・`--help` は Claude 用と共通です。`--local`・`--local-model`・`--voice-line` はエラーになります。

**初回の「Hooks need review」では「2. Trust all and continue」を選んでください。** 後からなら `/hooks` で音声用フックを許可できます。フックのコマンド文字列は起動ごとに変わらないので、同じ Python と設置場所なら毎回信頼し直す必要はありません。Python や設置場所を変えたときは、もう一度確認してください。

Linux は `codex_screen.py` で端末の可視画面を再現し、一番下の `›` から入力欄を判断します。通常の入力欄が連続2秒見えると起動の印を外し、貼り付け前にも空欄が0.3秒続いていることを確認します。確認・更新・フック一覧には声を届けず、利用者の書きかけがあるときも断ります。貼り付け後は0.15秒以上待ち、最長1.5秒以内に送信文が入力欄へ現れた場合だけ Enter を送ります。途中で確認画面に変わった場合や表示を確認できない場合は Enter を送りません。貼り付けた文は残します。入力待ちの期限は4秒です。

PermissionRequest などのフックの印も併用します。利用者の Enter・数字・`y`・`n`・`p`・単独の Esc は従来どおり確認の印を一件ずつ解除します。道具別の印は対応する PostToolUse で解除し、Stop・UserPromptSubmit・Interrupt は全ての印を解除します。PreToolUse のフックは登録しません。

通常の入力欄の発言を利用者が Enter で送ったとき（`/` で始まるコマンドを除く）、または声を送ったときから10秒以内に SessionStart または UserPromptSubmit が来なければ、音声入力を止めてフックの許可を一度だけ案内します。後からそのフックが来れば復帰します。信頼確認や `/model` の Enter は発言として数えません。届けられなかった通知とフック未許可の通知は、改行せず画面の1行目に6秒間表示し、現在の画面の1行目へ戻します。

**Windows の Codex 対応は実機未確認です。** `CONOUT$` の可視範囲を読み、同じ入力欄判定を使います。画面を読めれば最初の一言から声で届きます。読めない場合は従来どおり、最初の一言をキーボードで送り、SessionStart または UserPromptSubmit を待ちます。利用者のキーによる印の解除は行わず、フックで解除します。許可の判断は利用者が画面で行い、音声用フックは標準出力に何も出さず終了コード0で終わります。

音声用以外の引数はそのまま Codex に渡します。`codex-voice exec ...`・`review`・`login`・`logout`・`mcp`・`plugin`・`app-server`・`completion`・`update`・`doctor`・`sandbox`・`apply`・`cloud`・`features`・`--version` などでは音声を起動しません。`codex-voice resume --last` と `codex-voice fork --last` は音声を使います。Codex 自体の説明は `codex --help` です。

フックと読み上げの書き方は、起動引数の `-c` で渡します。利用者の AGENTS.md や Codex の設定ファイルには書き込みません。ただし **`-c developer_instructions=…` は、利用者が設定した同名の `developer_instructions` を、この起動中だけ上書きします。** 改行・引用符・日本語は TOML の文字列として引用します。

長い返答では、生成中の画面に空行と次の段落が見えたところで、最初の段落を読み上げます。入力制限で使っている画面から `codex_screen.py` が折り返しをつなぎ、`codex_gate.py` を通して `codex_watch.py` に冒頭を渡します。入力後に書き始めを確認できた日本語の通常の文（10〜200文字、句点・疑問符・感嘆符で終了）が対象です。画面全体は保存しません。画面を読めない、表示形式が違う、段落が一つだけなど、区切りが分からない場合は、従来どおり完成した記録から読みます。

`codex_hook.py` が入力制限と監視先の更新を行い、`codex_watch.py` が会話記録の `response_item` のうち assistant の `commentary`・`final_answer` を読みます。先に送れた冒頭と完成した文が空白を除いて一致すれば、末尾の質問や `--detail` の残りだけを読みます。日本語・中国語の扱いは既存の `hook.py` と共通です。監視は起動元ごとに一つで、途中参加時や `resume`・`fork`・`/new` の記録切替時には、その時点より後だけを読みます。書きかけの記録は行の完成を待ちます。SessionEnd または起動元の終了で監視も終了します。

Claude と Codex を混ぜて複数起動しても、同じ音声サービスと耳の切替を使います。最後にキーボードで操作した会話に声が届きます。終了時の共有・引き継ぎ・`--keep`・`--stop` の範囲も共通です。

追加試験は `python3 voice_claude/test_codex.py`。標準ライブラリだけで、偽の Codex を疑似端末で動かし、起動・許可画面・分割出力・フック未信頼・解除・貼り付け後の確認・引数の引用・非会話の素通し・記録監視・耳の切替を検査します。`test_windows.py` の Unix 固有モジュールなしの読み込み試験にも、Codex 用の三つのモジュールを含めています。

## 声と聞き取りの自動ダウンロード

選んだ声と聞き取りの分だけ、起動前に取得・検査します。既定は nemo6 と large-v3-turbo。`--low-vram` は既定と同じ、`--no-vram` は指定した Nemo の声と small を CPU で使います。`--no-speak` / `--no-mic` で無効にした係のファイルは取りません。準備中は名前・容量・進み具合を一行で表示し、そろっていれば表示しません。失敗した係は起動せず、キーボードでの会話を続けられます。`--status` で全対象の不足容量を確認できます。

保存先は `CLAUDE_VOICE_MODELS`、設定ファイルの `models_dir`、OS の既定の順です。Windows の既定は `%LOCALAPPDATA%\claude-voice\models`、Linux は `~/.local/share/claude-voice/models`。保存先を変更する場合は `~/.config/claude-voice/config.json` の既存設定に次を加えてください（設定ファイルは自動作成しません）。

```json
{"models_dir": "~/ai-tools/claude-voice-models"}
```

HF のファイルは `hub/models--組織--名前/snapshots/固定版/` と `refs/main` に置きます。既存キャッシュや一覧に記載したローカル複製は、SHA-256 が一致した場合だけリンクし、リンクできなければ複製します。元のキャッシュは変更しません。検査後の子プロセスには専用の `HF_HOME` とオフライン指定を渡します。辞書は別URLから tar.gz を取得し、危険なパス・リンクを拒んで展開後の4ファイルも検査します。

配布版・サイズ・SHA-256 は `assets.json` に固定しています。不一致のファイルは使わず、途中ファイルも削除します。正常な途中ファイルは再実行で再開できます。照合済みのパス・サイズ・更新時刻等を `verified.json` に記録し、変更がなければ再計算を省きます。

発話区間検出は Silero VAD の ONNX を使います。聞き取りはマイクの配列を直接渡し、PyAV を使いません。自己点検の PCM WAV は標準の wave と numpy で読みます。一般の音声ファイルを読み込む用途には対応しません。

専用保存先の `.part` と `verified.json` は停止中に手で消して構いません（再開または照合の記録が失われます）。モデルや辞書を消すと次回再取得になります。大きいものは再取得時間を確認してから削除してください。取得済みの利用条件や通知文も、資産とともに保管してください。

通信不要の試験は `python3 -m unittest voice_claude.test_assets.OfflineTest`。ローカルHTTPの試験はソケットを使えない環境では省略されます。VAD比較は `.venv/bin/python voice_claude/test_vad.py` で既存の録音4本と旧モデルを読み、32ms単位の発話区間の重なり90%以上・全体の不一致10%以下を確認します。必要な実物や依存がない環境では省略します。

録音中は、声を届ける端末の1行目に「● 録音中」と実際の送信・取消キーを表示し、丸印を0.5秒ごとに点滅させます。文字起こし中は「… 文字にしています」に変わり、完了・取消または通知から30秒で元の行へ戻ります。録音中だけ端末タイトルにも印が付きます。`--no-mic` では表示しません。Windows はタイトルのみ点滅させます（実機未確認）。追加試験は `python3 voice_claude/test_indicator.py` です。


## 実行環境の自動導入

既存の環境を先に探し、無い場合だけ選んだ声と聞き取りの環境を作ります。
端末では保存先・概算容量・時間を表示し「入れますか [Y/n]」と確認します。
端末以外では導入せず、その係の準備を止めます。
`claude-voice --setup --voice nemo6` は確認を省略して環境とモデルをそろえ、会話を起動せず終了します。
`--low-vram`・`--no-vram` も通常起動と同じ声の選択に従います。
`--status` で各環境の場所と有無を確認できます。

保存先は `CLAUDE_VOICE_ENVS`、設定ファイルの `envs_dir`、OS の既定の順です。
Linux は `~/.local/share/claude-voice/envs`、Windows は `%LOCALAPPDATA%\claude-voice\envs`。
Windows の既定パスに非 ASCII 文字がある場合は `C:\claude-voice\envs` を使います。
uv と対象の Python（声 3.10、聞き取り 3.13）は先に導入してください。Python 本体の自動取得は無効です。uv のキャッシュ設定は変更しません。

Python パッケージは各環境のハッシュ付き lock を `--frozen` で適用します。途中の失敗は `.partial` に残し、次回は作り直します。既存の環境は変更しません。導入時間や声の話し始めまでの時間は、利用環境で測定してください。

## Nemo の声と保存する部品

声は VOICEVOX Nemo のみです。女声1〜6は `nemo1`〜`nemo6`、男声1〜3は `nemo-m1`〜`nemo-m3`。既定は女声6です。起動時にも「VOICEVOX Nemo 女声6」のように使用する声を表示します。全声で `n0.vvm` を共有します。

声は常に CPU で処理します。`--low-vram` を追加しても声の種類と実行方法は変わりません。GPU を使わない場合は `--no-vram` を指定し、聞き取りも CPU に切り替えます。処理時間と音量の実機での値は検証報告に記録してください。

VOICEVOX core、声の vvm、辞書、OS に合う VOICEVOX ONNX Runtime を使います。取得先と固定ハッシュは `assets.json`、Python の環境は `envs/voicevox` と `envs/stt`、版の対応は `runtimes.json` にあります。モデル保存先の `voicevox/dic`、`voicevox/ort-linux`（Windows は `ort-win`）に辞書や実行部品を展開し、付属する COPYING、TERMS.txt、third-party-notices.html も保管します。

手元の資産を使う場合は `VOICEVOX_MODELS_DIR`（vvm のフォルダ）、`VOICEVOX_DICT_DIR`、`VOICEVOX_ONNXRUNTIME`（ライブラリ本体）を指定できます。専用環境は `VOICEVOX_DIR`（.venv を含むフォルダ）で指定します。サーバーはローカルの `127.0.0.1:5005` を使います。

## 準備中に届いた返答

読み上げの起動中に届いた返答は、実行時フォルダに一時保存します。準備後に会話ごとに最大2件を読み、120秒で期限切れにします。次の送信・発話開始で、その会話の預かりを取り消します。閉じた会話の返答も読みません。読み終えた預かりファイルは削除します。別の窓の送信で他の会話の預かりまで消えないことも検証します。

## 使用条件と実機の確認

声やモデルの使用条件は [最上位の説明](../README.md#声と使用条件) と [第三者の通知](../THIRD_PARTY_NOTICES.md) を参照してください。
Windows の導入は [Windows手順書](Windows手順書.md)、詳しい実機試験は [検証の指示書](Windows検証_ClaudeCode向け.md)、記録は [報告の書式](Windows検証_報告の書式.md) を使います。窓とタブの送り先、別の会話の送信中の読み上げ継続、タイトルの復元、Nemo の話し始めと音量、PyAV なしの聞き取り、スマート アプリ コントロールによる部品の阻止を確認します。未確認の項目を成功として扱わないでください。
