import socket
import sounddevice as sd
import opuslib
import numpy as np

UDP_IP = "0.0.0.0"
UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

samplerate = 48000
channels = 1
frame_size = 960

decoder = opuslib.Decoder(samplerate, channels)

stream = sd.OutputStream(samplerate=samplerate, channels=channels, blocksize=frame_size)
stream.start()

print("Recebendo áudio... Ctrl+C para sair")

while True:
    data, addr = sock.recvfrom(4096)
    decoded = decoder.decode(data, frame_size)
    # decoder.decode já retorna bytes em int16
    audio = np.frombuffer(decoded, dtype=np.int16).astype(np.float32) / 32767.0
    stream.write(audio)

