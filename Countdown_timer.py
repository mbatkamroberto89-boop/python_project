import time
input_time = int(input("Input the duration in seconds "))
print("Time left  in seconds")
def countdown_time(input_time):
    while input_time > 0: 
        minutes = input_time // 60
        seconds = input_time % 60  # alternative :minutes, seconds = divmod(input_time, 60) 
        print(f"{minutes:02d}:{seconds:02d}", end= "\r")
        time.sleep(1)
        input_time -= 1 
    
    if input_time == 0 : 
        print("00:00")
        print("Fire in the hole!!")
countdown_time(input_time)
