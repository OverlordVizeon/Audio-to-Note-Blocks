import librosa
import pynbs

import cqt
import normalize_instruments

# USER SETTINGS
AUDIO_PATH = r"D:\Downloads\Vizeon.wav"
SOUNDS_PATH = r"D:\Software\Minecraft Note Block Studio\Data\Sounds"

SONG_NAME = "export.nbs"
TICKS_PER_SECOND = 20
STEREO = True
A4 = 440 # Don't change this unless you know what you're doing

# CONSTANTS
A0_TO_A4 = 49
A0_TO_FSHARP3 = 33
ABSOLUTE_NOISE_FLOOR = 0.001
OCTAVE_SIZE = 12

# EXECUTION
if __name__ == "__main__":
    print("Loading song...")
    samples, sample_rate = librosa.load(AUDIO_PATH, sr = None, mono = not STEREO)
    print("Done!")

    print("Normalizing note block sounds...")
    normalization_factors = normalize_instruments.get_normalization_factors(SOUNDS_PATH, OCTAVE_SIZE, A0_TO_FSHARP3)
    print("Done!")

    