import wave
from scipy.fftpack import fft
from scipy.io import wavfile
import matplotlib.pyplot as plt
import numpy as np

file = "audio/freesound_community-c6-102822.wav"

samplerate, data = wavfile.read(file)
numchannels = data.shape[1] # type: ignore
numsamples = data.shape[0]
length = data.shape[0] / samplerate
print(f"number of channels = {data.shape[1]}") # type: ignore
print(f"length = {length}s")

# signal = data[:,0][:numsamples//2]
# yf = fft(signal)
# yf = yf[:len(yf)//2]
# yf = np.abs(yf)
# freq = np.linspace(0, len(yf), len(yf))
# sorted = np.sort(yf)[::-1]
# print(sorted[:100])

# def plotrange(start, stop):
#     a = freq[start:stop]
#     b = yf[start:stop]
#     plt.plot(a, b)
#     plt.show()

# plotrange(0, 1000)

time = np.linspace(0., length, data.shape[0])
plt.plot(time, data[:, 0][:numsamples], label="Left channel")
plt.plot(time, data[:, 1], label="Right channel")
plt.legend()
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.show()