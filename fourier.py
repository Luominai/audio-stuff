from scipy.fftpack import fft
import matplotlib.pyplot as plt
import numpy as np

start = 0
stop = 1
num_samples = 600

def pure_sin(x, freq, amp=1.0):
    return amp * np.sin(freq * 2.0 * np.pi * x)

x = np.linspace(start, stop, num_samples) 
y = 0 + pure_sin(x, 50) + pure_sin(x, 80, 0.5) + pure_sin(x, 30, 0.3)
yf = fft(y)

# the first half of yf is the amplitude of positive frequencies. the second half is the amplitude of negative frequencies
# for real valued x, the second half is symmetric to the first, so we cut it out
yf = yf[:len(yf)//2]
yf = np.abs(yf) / (num_samples / 2)
# since we effectively reduce the shape of y by cutting its x-axis in half, we need to reshape x to fit the data
xf = np.linspace(start, len(yf), num_samples//2)

fig, ax = plt.subplots()
ax.plot(xf, yf)
plt.show()
print(yf[50], yf[80], yf[30])
