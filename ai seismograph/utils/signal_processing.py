from scipy.signal import butter, filtfilt

def bandpass_filter(signal, lowcut=0.5, highcut=10, fs=50):
    b, a = butter(4, [lowcut, highcut], btype='band', fs=fs)
    filtered = filtfilt(b, a, signal)
    return filtered