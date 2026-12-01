import numpy

__all__ = ["cqt"]

def cqt(samples, sample_rate, lowest_frequency, octaves = 6, bins_per_octave = 36, hop_length = 512):
    constant_quality_factor = 1 / (2 ** (1 / bins_per_octave) - 1)
    
    spectrum = []

    for bin_i in range(octaves * bins_per_octave):
        window_size = int(numpy.ceil(sample_rate * constant_quality_factor / (lowest_frequency * (2 ** (bin_i / bins_per_octave)))))
        half_window = window_size // 2
        padded_samples = numpy.pad(samples, half_window)

        window = numpy.hanning(window_size)
        window /= numpy.sum(window)
        kernel = 2 * window * numpy.exp(-2j * numpy.pi * constant_quality_factor * numpy.arange(window_size) / window_size)

        bin_amplitudes = []
        for center in range(half_window, half_window + len(samples), hop_length):
            window_samples = padded_samples[center - half_window : center - half_window + window_size]
            bin_amplitudes.append(float(numpy.abs(numpy.dot(window_samples, kernel))))

        spectrum.append(bin_amplitudes)

    return spectrum