from datetime import datetime as dt
# This function will calculate number of days between user input date and current date
def get_days_from_today(date):
    try:
        current_date=dt.now()                                                         # current date 
        user_date=dt.strptime(date,"%Y-%m-%d")                                        # converting user input date to datetime object
        difference=current_date.toordinal()-user_date.toordinal()                            # calculating difference in days between these dates
        print(f"The difference between today and user input date is {difference} days")
    except ValueError:                                                                       # warning in case of incorrect date format input
        print("Your date has incorrect format. Please ensure your date exists in calendar and it matches format YYYY-MM-DD.")

get_days_from_today("2025-12-04")

