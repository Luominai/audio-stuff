from scipy.fftpack import rfft, irfft
from scipy.io import wavfile
import matplotlib.pyplot as plt
import numpy as np

def strongestfrequencies(amplitudes, n=100):
    frequencies = np.arange(len(amplitudes))
    sines = np.rec.fromarrays([frequencies, amplitudes], dtype=[('frequency', int), ('amplitude', float)])
    sines = sorted(sines, key=lambda tuple: abs(tuple[1]))
    sines = sines[::-1]

    strongest = np.zeros(shape=(len(amplitudes),))
    topn = sines[:n]
    for (freq, amp) in topn:
        strongest[freq] = amp

    return strongest

file = "audio/freesound_community-c6-102822.wav"
output = "audio/fft_freesound_community-c6-102822.wav"

samplerate, data = wavfile.read(file)
numsamples = data.shape[0]
numchannels = data.shape[1] # type: ignore
length = numsamples / samplerate
print(numsamples, samplerate)

raw = data[:,0]    # grab channel 1 data
freq = rfft(raw)     # fft the data
strongest = strongestfrequencies(freq, 10000) # filter out the frequencies and leave only the top n
signal = irfft(strongest)   # inverse fft on the top 100 frequencies

fig, (ax1, ax2, ax3, ax4) = plt.subplots(4)
ax1.plot(np.linspace(0, length, len(raw)), raw)
ax2.plot(np.linspace(0, len(freq), len(freq)), freq)
ax3.plot(np.linspace(0, len(freq), len(freq)), strongest)
ax4.plot(np.linspace(0, length, len(signal)), signal)

signal = signal.astype(np.int16)    # convert the signal to 16 bit ints because that's what wavs use
# signal = np.array((signal, signal)).T   # shape the signal into (49536, 2) for 2 channel audio
wavfile.write(output, samplerate, signal)   # write the signal using the same sample rate (24000) as the source
plt.show()