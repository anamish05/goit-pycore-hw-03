from datetime import datetime as dt
from datetime import timedelta
users = [
    {"name": "John Doe", "birthday": "1985.11.03"},
    {"name": "Jane Smith", "birthday": "1990.11.07"},
    {"name": "Ann", "birthday": "1997.10.25"},
    {"name": "Olga Mate", "birthday": "1999.11.20"},
]
#This function returns colleagues who celebrate their BD this week
def get_upcoming_birthdays(users):
    current_date=dt.today().date()              #current date
    next_week=current_date+timedelta(days=7)    #next 7 days
    upcoming_bd=[]
    for user in users:  
        birthday=dt.strptime(user["birthday"], "%Y.%m.%d").date()        #convert BD to datetime format
        bd_this_year=birthday.replace(year=current_date.year)            #celebration year
        if bd_this_year<current_date:                                    #if BD already passed, congratulate next year
            bd_this_year=bd_this_year.replace(year=current_date.year+1)
        if current_date<=bd_this_year<=next_week:                        #if BD is within this week
            congrat_date=bd_this_year
            if congrat_date.weekday()==5:                                #if BD is on Saturday,congratulate on Monday
                congrat_date+=timedelta(days=2)
            elif congrat_date.weekday()==6:                              #if BD is on Sunday,congratulate on Monday
                congrat_date+=timedelta(days=1)
            upcoming_bd.append({"name":user["name"],"congratulation_date":congrat_date.strftime("%Y.%m.%d")}) #add BD to the celebration list
    return upcoming_bd

upcoming_bdays=get_upcoming_birthdays(users)
print("List of the colleagues celebrating BD this week:",upcoming_bdays)