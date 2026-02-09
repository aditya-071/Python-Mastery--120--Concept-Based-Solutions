#Wap to calculate years,weeks amd days.
days=int(input("enter the days "))
years= days//365
remaining_days_after_calculating_years=days%365
weeks=remaining_days_after_calculating_years//7
days=remaining_days_after_calculating_years%7
print(years,"years",weeks,"weeks and ",days,"days.")

