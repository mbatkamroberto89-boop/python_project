import time
from scipy.io.wavfile import write
import sounddevice as sd 
import random 

name = input("Input your name: ")
No_rounds = int(input("Input how many rounds you wish to play:  "))

reaction_times = []

for i in range(No_rounds): 
        print(f"Round: {i + 1 }/{No_rounds}")
        


        for j in range(3):
                    time.sleep(0.5)
                    print(f"{3 - j}s", end= "\r" )
                    time.sleep(0.5)
                    print( "   ", end = "\r") 
        time.sleep(random.randint(2,5))
        print("GO !!")
        start = time.perf_counter()
        input(f"Press Enter: ")
        end  = time.perf_counter()
        Elapsed_time = end - start 
        reaction_times.append(Elapsed_time)
        freq= 44100
        Recording = sd.rec((3*freq),freq,channels= 2)
        print(f"Recording sound now...", end = "\r")
        sd.wait()
        sd.play(Recording,freq)
        for y in range (3):
                    print("Playback started..." , end = "\r")
                    time.sleep(0.5)
                    print("                     " , end = "\r")
        sd.wait()


        filename = input(f"with what  name do you wat to save the wavfile: ")
        write(f"{filename}_round_{i + 1}.wav",freq,Recording)           
Fastest_reaction_time = min(reaction_times)
Average_reaction_time = sum(reaction_times)/No_rounds
print(f"Fastest Reaction time: {Fastest_reaction_time}s")
print(f"Average Reaction time: {Average_reaction_time}s")


          


