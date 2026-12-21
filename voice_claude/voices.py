"""VOICEVOX Nemo の声の一覧。"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PORTS = {'voicevox': 5005}
VOICEVOX = {}
VOICES = []
for name, sid, gender in [*[(f'nemo{i+1}', sid, '女性') for i,sid in enumerate([10005,10007,10004,10003,10008,10006])], *[(f'nemo-m{i+1}', sid, '男性') for i,sid in enumerate([10001,10000,10002])]]:
    label = 'VOICEVOX Nemo ' + ('男声' + name.removeprefix('nemo-m') if name.startswith('nemo-m') else '女声' + name.removeprefix('nemo'))
    VOICEVOX[name] = (sid, 'n0', label)
    VOICES.append((name, 'voicevox', name, gender, label))
CPU_BACKENDS = ('voicevox',)

def pad(text, width):
    """全角を2桁として右を空ける (画面で列をそろえる)"""
    return text + ' ' * max(0, width - sum(2 if ord(c) > 0x2e80 else 1 for c in text))


def resolve(name):
    key = name.strip().lower().removeprefix('voicevox:')
    if key in VOICEVOX:
        return 'voicevox', key
    raise ValueError('この版では使えません。使える声: ' + '、'.join(VOICEVOX))


def known(name):
    try:
        resolve(name)
        return True
    except ValueError:
        return False


def table():
    return '\n'.join('  '+pad(n, 12)+g+'  '+t for n,_,_,g,t in VOICES) + '\n  声の VRAM は 0。既定 nemo6。利用時に「VOICEVOX Nemo」の表記が必要です。'


def server_command(backend, port, windows=None):
    from . import runtimes
    if backend != 'voicevox':
        raise ValueError(backend)
    python = runtimes.find('voicevox')
    return ([str(python), str(ROOT / 'voicevox_server.py'), '--port', str(port)], str(ROOT), {}) if python else None
