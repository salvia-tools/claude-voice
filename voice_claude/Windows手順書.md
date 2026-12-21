# Windows で claude-voice を使う手順書

上から順にやれば動く形にまとめた。

対象は Windows 11 の Windows Terminal と PowerShell です。Nemo は CPU、聞き取りは GPU または CPU で動きます。新しい構成の Windows 実機での結果は、下の検証手順で確かめてください。導入時間や必要な空き容量は環境により変わります。

---

## 1. 先に入れるもの

Python が初めての PC では管理者の確認画面が出ます。「はい」でよいです (py.exe が C:\Windows に入ります。これが普通です)。

PowerShell (管理者でなくてよい) で上から順に。`winget` が無いと言われたら、Microsoft Store の「アプリ インストーラー」を更新する。

| 何 | 入れ方 | 何に使う |
|---|---|---|
| NVIDIA のドライバ | NVIDIA の公式サイトか GeForce Experience / NVIDIA App で最新に。**572.61 以上** | GPU で聞き取りを行う場合の CUDA 用 |
| Git | `winget install --id Git.Git -e` | GitHub からソースを取得する場合に使う |
| Python 3.10 | `winget install --id Python.Python.3.10 -e` | VOICEVOX Nemo の実行環境 |
| Python 3.13 | `winget install --id Python.Python.3.13 -e` | 聞き取りの実行環境。`claude-voice` の入口は 3.10 以上のどれかで動く (標準の部品だけ使う) |
| uv | `winget install --id astral-sh.uv -e` | 声と聞き取りの実行環境を、版とハッシュを固定して作る |
| ffmpeg | `winget install --id Gyan.FFmpeg -e` | 声を鳴らす (`ffplay`) |
| Claude Code | `irm https://claude.ai/install.ps1 \| iex` | 本体 |
| Codex (使うなら) | `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 \| iex"` | `codex-voice` |

Python は python.org の公式版を、声ごとに決まった版で入れる (winget は python.org の配布物を落として入れるだけ)。**すでに同じ版 (3.10.x など) が入っていれば、入れなくてよい。**
claude-voice は py.exe を使わない (`bin\voice-python.cmd` が uv で Python を探す)。`python` と打つと Microsoft Store が開くのは代役で、Python 本体ではない。実行環境を作る道具 (uv) は、ネットから Python を自分で取ってこない設定にしてあるので (配布元を PyPI・PyTorch・GitHub の決まったリポジトリに絞るため)、要る版が無いとそこで止まる。

入れ終わったら **PowerShell を一度閉じて開き直し**、次が全部答えることを確かめる。

```powershell
nvidia-smi
git --version
uv python list --only-installed --no-python-downloads   # 3.10 と 3.13 が並べば OK
uv --version
ffplay -version
claude --version
codex --version   # Codex を使うときだけ
```

`claude` を初めて起動するとログインを聞かれるので、ここで一度 `claude` を起動してログインしておく (終わったら `/exit`)。

---

## 2. リポジトリを取得する

GitHub の公開ページから ZIP をダウンロードして展開する方法と、Git で取得する方法のどちらも使えます。リポジトリの URL は、取得元のページの「Code」で確認してください。ZIP には親フォルダが付くことがあるため、展開後に `bin` と `voice_claude` が直下にあるフォルダを探します。以下では、そのフォルダを `C:\claude-voice` に配置したものとして説明します。別の場所ならコマンドのパスを読み替えてください。

ZIP の場合はエクスプローラーの「すべて展開」を使えます。PowerShell なら次のように展開できます。ファイル名は取得したものに合わせます。

```powershell
Expand-Archive -Path $HOME\Downloads\claude-voice.zip -DestinationPath C:\claude-voice-unpack
```

Git の場合は `git clone <公開ページで確認したURL> C:\claude-voice` を実行します。山括弧の部分は実際の URL に置き換えます。
どちらの場合も次で入口が見つかることを確かめます。

```powershell
cd C:\claude-voice
Test-Path .\bin\claude-voice.cmd
.\bin\claude-voice.cmd --help
```

`True` と日本語のヘルプが出れば、配置は合っています。Python の部品とモデルは同梱せず、3章で取得します。以前の版の上へ展開すると不要なファイルが残るので、新しいフォルダへ置いてください。説明中のパスをそろえやすいよう、ASCII のパスを例にしています。

### パスを通す

`claude-voice` と打つだけで起動できるようにする。

```powershell
[Environment]::SetEnvironmentVariable('Path', [Environment]::GetEnvironmentVariable('Path','User') + ';C:\claude-voice\bin', 'User')
```

PowerShell を開き直す。

---

## Claude Code に検証を任せるとき

1 章 (先に入れるもの) と 2 章 (リポジトリを取得) まで済ませたら、PowerShell で次のように頼むと、3 章以降を Claude Code が順に進めて報告を書く。
マイクを使う項目 (B1〜B7) は、Claude Code が「何をしてほしいか」を伝えてくるので、別の PowerShell の窓で操作して、結果を答える。

```powershell
cd C:\claude-voice
claude
```

Claude Code に言うこと:

> `C:\claude-voice\voice_claude\Windows検証_ClaudeCode向け.md` を読んで、その通りに検証して。報告は `Windows検証_報告の書式.md` の形で書いて。

報告は `C:\claude-voice\report\<日時>\` にできる。うまくいかない項目があれば、その報告を Claude に読ませて相談する。

## 3. 声と聞き取りをそろえる (初回だけ)

```powershell
cd C:\claude-voice
.\bin\claude-voice.cmd --setup
```

これで、標準の声 (nemo6) と聞き取り (large-v3-turbo) に要るものを全部そろえる。

| 何を | どこから | どこへ |
|---|---|---|
| 実行環境 (Python と torch など) | PyPI、PyTorch、VOICEVOX の固定された配布物。版とハッシュは `voice_claude\envs\` と `runtimes.json` に固定 | `%LOCALAPPDATA%\claude-voice\envs` (ユーザー名に日本語があれば `C:\claude-voice\envs`) |
| モデル (声と聞き取り) | Hugging Face と VOICEVOX の決まった版。大きさと SHA-256 を照合 | `%LOCALAPPDATA%\claude-voice\models` |

- 容量の目安は約 9GB です (Linux で空の状態から入れて、実行環境 6.6GB、モデル 1.8GB、時間は 7 分半)。Windows では未測定で、時間は回線と PC で変わります。
- 実行環境の中身は uv の置き場所 (`%LOCALAPPDATA%\uv\cache`) と共有する形 (ハードリンク) で置かれるので、二重には場所を取らない。**同じドライブにあるときだけ**そうなるので、`CLAUDE_VOICE_ENVS` で別のドライブを指定すると倍近くになる
- 途中で止まったら、もう一度同じコマンドを打つ。作りかけ (`〜.partial`) は消して最初から作り直す
- 版の固定: Python の部品はハッシュ付きの lock に従います。声は `n0.vvm`、辞書、OS に合う ONNX Runtime を取得し、大きさと SHA-256 を照合します。利用条件のファイルも保存します。
- 別の声は `claude-voice --setup --voice nemo-m1` のように指定します。`--no-vram` は聞き取りも CPU にする指定で、声を変える指定ではありません。
- 置き場所を変えたいときは、環境変数 `CLAUDE_VOICE_ENVS` (実行環境) と `CLAUDE_VOICE_MODELS` (モデル) で指定する
- 前の版を使っていた PC では、聞き取りの実行環境とモデルを使い回すので、準備は 1 分ほどで終わる (GTX 1650 のノートで 33 秒)。そのとき聞き取りの環境から動画の部品 (PyAV) を外すので、前の版の自己点検は動かなくなる。前の版の会話そのものは配列で渡すので影響しない見込み

そろったかは次で見る。

```powershell
claude-voice --status
```

---

## 4. 最初に確かめる手順 (6 段階)

`voice_claude\README.md` の「Windows で最初に確かめる手順」と同じもの。

1. `claude-voice --help`。日本語の説明と話すキーが出て、音声も Claude も起動しなければ成功
2. `claude-voice --version`。Claude の版だけが出れば成功
3. `claude-voice`。必要なものを準備してから Claude の画面が開き、準備ができると一度だけ「音声の準備ができました。」と鳴り、黒い窓が増えなければ成功。別の PowerShell で `claude-voice --status` を打つと、準備の状態・実際のキー・ログの場所が出る
4. 表示された話すキー (Win+Z。ほかで使われていれば Ctrl+Alt+Z) を押し、「日本語と絵文字について教えて」と話して、もう一度押す。一行の入力として届き、返事が読まれれば成功。取消キー (Win+X か Ctrl+Alt+X) も試す
5. Claude に許可の確認や質問を出させ、その画面のときに話す。入力されずに「確認待ち」と聞こえれば成功。画面で答えた後は、また声が届くことを確かめる
6. 二つ目の `claude-voice` を起動し、一つ目を閉じても声が使えること、最後を閉じると `--status` が停止中になることを確かめる。その後 `claude-voice --auto` (押さずに話す) で、録音・取消・止める/再開も試す

Codex は `codex-voice` で同じように試せる。

---

## 5. 普段の使い方

| やりたいこと | コマンド |
|---|---|
| 起動 | `claude-voice` |
| 押さずに話す | `claude-voice --auto` |
| 声を変える | `claude-voice --voice nemo-m1` (一覧は `claude-voice --voices`) |
| 返事を詳しく読む | `claude-voice --detail` |
| 状態を見る | `claude-voice --status` |
| 音声を止める | `claude-voice --stop` |

### どれで起動するか (GPU に合わせて選ぶ)

| 使い方 | 起動のしかた | 声 | 会話中の VRAM の合計 |
|---|---|---|---|
| GPU で聞き取る | `claude-voice` | 指定した Nemo (CPU) | 約 1.2GB (声は 0)。GTX 1650 のノートで 0.85GB |
| 以前の指定を引き継ぐ | `claude-voice --low-vram` | 既定と同じ | 既定と同じ構成 |
| GPU を使わない・無い | `claude-voice --no-vram` | 指定した Nemo (CPU) | GPU は使わない |

`--low-vram` はこの版では既定と同じです。聞き取りは通常 large-v3-turbo、`--no-vram` では small を使います。声の話し始めまでの秒数や音量は、この構成で実際に確かめてください。

---

## 6. うまくいかないとき

Claude に相談するときは、次の 3 つのログと `claude-voice --status` の結果を見せる。`token` の入った `.json` は見せなくてよい。

| ログ | 場所 |
|---|---|
| 読み上げ | `%LOCALAPPDATA%\claude-voice\clip_tts.log` |
| 聞き取り | `%LOCALAPPDATA%\claude-voice\mic_stt.log` |
| フックの失敗 | `%LOCALAPPDATA%\claude-voice\claude-voice.log` |
| 声の係 | `%TEMP%\voicevox-server.log` |

前回の分は `.log.1` として一つ残る。

よくありそうなこと:

| 症状 | 見るところ |
|---|---|
| `uv` か `git` が見つからない | 1 章を入れた後、PowerShell を開き直したか |
| 「No interpreter found for Python 3.10」のように Python の版で止まる | その版を 1 章の winget で入れる (`uv python list --only-installed --no-python-downloads` で確かめる) |
| 「既存の不完全な環境を上書きできません」 | 置き場所 (`envs` の下) に、途中で止まった同じ名前のフォルダが残っている。中を確かめてから消し、`--setup` をやり直す |
| `cublas64_12.dll is not found` | 聞き取りの実行環境が途中までしか入っていない。`claude-voice --setup` をもう一度 |
| 声が鳴らない | `ffplay -version` が答えるか |
| 話すキーが効かない | `claude-voice --status` の「話すキー」。Win+Z がほかで使われていると Ctrl+Alt+Z になる |
| `mic_stt.log` が 0 バイト | 準備が終わる前にキーを押した型。少し待ってから押す |


## スマート アプリ コントロール

スマート アプリ コントロールがオンだと、Python の依存 DLL などが止められる場合があります。VOICEVOX の部品が止められるかは未確認です (オフの PC では止められなかった)。

管理者ではない PowerShell で次を実行し、状態を記録します。

```powershell
Get-MpComputerStatus | Select SmartAppControlState
```

Windows セキュリティの「アプリとブラウザー コントロール」からも状態を確かめます。取得できない場合は、その旨を報告してください。オンのまま `--setup`、自己点検、実際の起動を試し、阻止されたら警告の本文・部品名・エラー番号・時刻を記録します。阻止されなかった場合も、試した範囲を記録します。設定を無効にすることを導入の前提にはしません。

## 7. Windows Terminal と話すキー

PowerShell は Windows Terminal の中で開いてください。入口は `.\bin\claude-voice.cmd` です。PATH が通った後は `claude-voice` だけでも起動できます。PowerShell はカレントフォルダのコマンドに ` .\ ` が必要なので、見つからないときはこの形で試します。

Win+Z をほかの機能が使って登録できない場合は Ctrl+Alt+Z、取消の Win+X を登録できない場合は Ctrl+Alt+X に切り替わります。起動時の表示と `--status` に出る実際のキーを使ってください。どちらも登録できない場合はログを確認し、`--auto` も検証します。

マイク単体でキーを明示する場合は次の形です。通常の起動と同時に別のマイクを起動しないでください。

```powershell
.\bin\voice-python.cmd mic_stt.py --talk --key ctrl+alt+z --cancel-key ctrl+alt+x
```

Terminal の二つのタブは同じウィンドウを共有します。二つの独立した窓の試験に加え、同じ窓のタブでも、選択中の会話に届くか確かめます。録音開始後にタブを移動しても送り先はその録音の開始時の会話です。録音・取消・送信・終了後にタイトルへ一時的な判別文字や録音の印が残らないことも見ます。

## 8. 消し方と移行

1. すべての会話を終了し、`claude-voice --stop`（PATH が無ければ `.\bin\claude-voice.cmd --stop`）で残った音声を止めます。`--status` が停止中であることを確かめます。
2. `--status` に出る環境とモデルの保存先を確認します。この道具専用のものだけを削除します。既存環境を共有している場合は、その環境を消さないでください。
3. ソースを置いたフォルダ、不要になった `%LOCALAPPDATA%\claude-voice`、設定の `%APPDATA%\claude-voice` を削除します。ログに必要な記録があれば先に保管します。保存先を変更した場合は変更先も確認します。
4. ユーザーの PATH に追加した `C:\claude-voice\bin` だけを環境変数の編集画面で外します。PowerShell を開き直して反映します。
5. Python、Git、uv、ffmpeg はほかの用途で使っていない場合だけ、それぞれのアンインストール手順で削除します。

新しい版への移行では、設定ファイルの声を `nemo6` などに直し、古い声の環境やモデルを新しいものとして流用しないでください。モデルと実行環境の置き場所の優先順は [利用手順](README.md) にあります。
