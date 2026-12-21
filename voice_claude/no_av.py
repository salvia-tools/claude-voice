"""PyAV なしで配列による聞き取りを使うための補助。"""
import importlib.util
import sys
import types


def install():
    """PyAV が無い場合のみ代替モジュールを登録する。"""
    if 'av' in sys.modules or importlib.util.find_spec('av') is not None:
        return
    module = types.ModuleType('av')
    def unavailable(*args, **kwargs):
        raise RuntimeError('音声ファイルの読み込みには対応していません')
    module.open = unavailable
    module.__getattr__ = lambda name: unavailable if not name.startswith('__') else None
    sys.modules['av'] = module


def read_wav(path):
    """PCM WAV をモノラル 16kHz float32 配列にする。"""
    import wave
    import numpy as np
    with wave.open(path if hasattr(path, 'read') else str(path), 'rb') as wav:
        width, channels, rate = wav.getsampwidth(), wav.getnchannels(), wav.getframerate()
        raw = wav.readframes(wav.getnframes())
    if width == 1:
        data = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128) / 128
    elif width in (2, 4):
        data = np.frombuffer(raw, dtype='<i'+str(width)).astype(np.float32) / (2 ** (width*8-1))
    else:
        raise ValueError('対応する WAV は 8・16・32 bit PCM です')
    data = data.reshape(-1, channels).mean(axis=1)
    if rate != 16000 and len(data):
        if rate > 16000:
            taps = max(3, int(round(rate / 16000)) * 2 + 1)
            data = np.convolve(np.pad(data, (taps//2, taps//2), mode='edge'), np.ones(taps)/taps, mode='valid')
        data = np.interp(np.arange(round(len(data)*16000/rate))*rate/16000, np.arange(len(data)), data)
    return data.astype(np.float32)
