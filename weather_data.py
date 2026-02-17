from colorama import Fore, Style
import json
from geopy.geocoders import Nominatim
import msvcrt
from datetime import datetime

class info():

    def get_location_time():
        
        eg: str="e.g Hetauda, Nepal"
        print(Style.BRIGHT+Fore.LIGHTCYAN_EX+"Enter the location of the place of which you want the weather details.",Style.RESET_ALL)
        print("Location: ",end="")
        print(Style.DIM+eg+Style.RESET_ALL,end="")
        print("\rLocation: ",end="")
        first_char=str(msvcrt.getch().decode('utf-8'))    # msvcrt.getch() only takes one character as input without buffering
        print("\r                                  ",end="")
        location_rem: str=input(f"\rLocation: {first_char}")
        location=f"{first_char}{location_rem}"


        geolocator=Nominatim(user_agent="coordinate_finder_app")
        lat_and_long=geolocator.geocode(location)  # requests the location to the OpenStreetMap 
        lat=lat_and_long.latitude
        long=lat_and_long.longitude

        current_datetime=datetime.now()
        formatted_date=current_datetime.strftime("%d/%m/%Y")
        formatted_time=current_datetime.strftime("%I:%M %p")

        return lat, long, formatted_date, formatted_time
    
