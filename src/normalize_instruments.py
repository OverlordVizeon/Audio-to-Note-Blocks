import json

import librosa
import numpy
import pyloudnorm

A4 = 440
A0_TO_A4 = 49
A0_TO_FSHARP3 = 33
OCTAVE_SIZE = 12

__all__ = ["get_normalization_factors"]

def get_normalization_factors(sounds_path):
    instrument_json = open("src/instruments.json", "r", encoding="utf-8")
    instruments = json.load(instrument_json)

    octaves_json = open("src/octaves.json", "r", encoding="utf-8")
    octaves = json.load(octaves_json)

    for octave_i, octave in enumerate(octaves):
        instrument = octave[instrument]
        sound_file = instruments[instrument]["file"]
        instrument_path = rf"{sounds_path}/{sound_file}"

        instrument_samples, sample_rate = librosa.load(instrument_path, sr=None)

        key_offset = octave["key_offset"]
        
        for semitone in range(key_offset, key_offset + 12):
            pitch_shift = 2 ** ((semitone - 12) / 12)
            target_sample_rate = sample_rate / pitch_shift
            
            shifted_instrument_samples = librosa.resample(
                instrument_samples,
                orig_sr = sample_rate,
                target_sr = target_sample_rate
            )


