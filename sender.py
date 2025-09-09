import socket
import sounddevice as sd
import opuslib
import numpy as np

UDP_IP = "127.0.0.1"   # IP do receptor
UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

samplerate = 48000
channels = 1
frame_size = 960  # 20ms em 48kHz

encoder = opuslib.Encoder(samplerate, channels, opuslib.APPLICATION_AUDIO)

def callback(indata, frames, time, status):
    if status:
        print(status)
    # sounddevice dá float32 [-1.0, 1.0], precisamos de int16
    pcm = (indata[:, 0] * 32767).astype(np.int16)
    encoded = encoder.encode(pcm.tobytes(), frame_size)
    sock.sendto(encoded, (UDP_IP, UDP_PORT))

with sd.InputStream(samplerate=samplerate, channels=channels,
                    blocksize=frame_size, callback=callback):
    print("Enviando áudio... Ctrl+C para sair")
    while True:
        pass

