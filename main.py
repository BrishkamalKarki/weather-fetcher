import requests
from colorama import Fore, Back, Style
from fetching_styles import styles
from weather_data import info


def weather_fetcher():

    styles.border()
    try:
        latitude, longitude, formatted_date, formatted_time = info.get_location_time()
        unit_for_measurement='metric'

        styles.loading_location()

        url_to_be_requested: str=f'https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&units={unit_for_measurement}&appid={"fc6b95eda4065f5a23593df12fb1b16f"}'
        weather_info =requests.get(url_to_be_requested) # requests the resources from the give url and assigns to the weather_info

        if (weather_info.status_code==200):

            styles.loading_data()
            resources=weather_info.json() #converts the json string to the python readable objects like dictionary and lists

            print("\r                                      ")

            
            print(f" {Fore.LIGHTGREEN_EX}Today {formatted_date} at {formatted_time}{Style.RESET_ALL}")

            print()
            print(Fore.BLACK,Back.YELLOW,Style.DIM,"Currently: ",resources["weather"][0]["description"],Style.RESET_ALL)
            print(Fore.MAGENTA,Back.BLUE,Style.DIM,"Temp: ",resources["main"]["temp"],"\u00b0C",Style.RESET_ALL)
            print(Fore.CYAN,Back.GREEN,Style.DIM,"Feels Like: ",resources["main"]["feels_like"],"\u00b0C",Style.RESET_ALL)
            print(Fore.CYAN,Back.LIGHTMAGENTA_EX,Style.DIM,"Pressure: ",resources["main"]["pressure"],"hPa",Style.RESET_ALL)
            print(Fore.CYAN,Back.LIGHTBLACK_EX,Style.DIM,"Humidity: ",resources["main"]["humidity"],"%",Style.RESET_ALL)

            
            print('\n')
            styles.border()

        elif (weather_info.status_code==404):
            print("Server not found!\n")
            styles.border()

    except:
        print(Fore.RED+"Invalid Location!\n"+Style.RESET_ALL)
        styles.border()


weather_fetcher()
