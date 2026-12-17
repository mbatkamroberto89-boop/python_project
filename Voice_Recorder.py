import sounddevice as sd 
from scipy.io.wavfile import write 
import time 
duration = int(input("Enter the recording duration in seconds: "))

freq = 44100 # standard frequency for sampling quality audio
Record = sd.rec(duration * freq , samplerate = freq , channels = 2 )
for i in range(duration): 
 print(f"Recording now.{duration - i  }s", end = "\r")
 time.sleep(0.5)
 print(" "*30 , end = "\r")
 time.sleep(0.5)

sd.wait()
print("Recording finished ")
input("Press Enter to start playback...")

sd.play(Record,freq)
for i in range(duration):
 print(f"Playing recorded audio now.{duration - i}s" , end = "\r")
 time.sleep(0.5)
 print(" "*30 , end = "\r")
 time.sleep(0.5)
sd.wait()
print("Play back finished")


filename = input("With what name do you want to save your recorded sound: ")
write(f"{filename}.wav",freq,Record)
