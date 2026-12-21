"""PyAV が無い環境と WAV 配列変換の確認。"""
import io
import sys
import types
import unittest
import wave
from unittest.mock import patch
from pathlib import Path as _Path
sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # 直接起動でも読めるように
from voice_claude import no_av


class NoAvTests(unittest.TestCase):
    def test_missing_av_fails_clearly_on_file_access(self):
        with patch.dict(sys.modules):
            sys.modules.pop('av', None)
            with patch.object(no_av.importlib.util, 'find_spec', return_value=None):
                no_av.install()
                module = sys.modules['av']
                no_av.install()
                self.assertIs(sys.modules['av'], module)
                with self.assertRaisesRegex(RuntimeError, '音声ファイルの読み込みには対応していません'):
                    module.open('audio.mp3')

    def test_existing_av_is_preserved(self):
        module = types.ModuleType('av')
        with patch.dict(sys.modules, av=module):
            no_av.install()
            self.assertIs(sys.modules['av'], module)

    def test_stereo_24khz_to_float32_16khz(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest('numpy が無い環境 (声の環境など) では飛ばす')
        stream = io.BytesIO()
        samples = np.full((2400, 2), 8192, dtype='<i2')
        with wave.open(stream, 'wb') as wav:
            wav.setnchannels(2)
            wav.setsampwidth(2)
            wav.setframerate(24000)
            wav.writeframes(samples.tobytes())
        stream.seek(0)
        result = no_av.read_wav(stream)
        self.assertEqual(result.dtype, np.float32)
        self.assertEqual(result.shape, (1600,))
        np.testing.assert_allclose(result, .25)
