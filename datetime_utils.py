from datetime import datetime

def get_date_time():
    now = datetime.now()

    print("\n======📆 Date & Time=====")
    print("Date:", now.strftime("%d-%m-%Y"))
    print("Time:", now.strftime("%I:%M:%S %p"))
