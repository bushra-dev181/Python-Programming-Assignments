days = int(input("Enter number of days: "))
original_days = days
years = days // 365
days = days % 365
weeks = days // 7
days = days % 7
print(original_days, "days =", years, "year(s),", weeks, "week(s) and", days, "day(s)")
