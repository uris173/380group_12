def getYearDays (year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return "366 дней (високосный код)"
    else:
        return "365 дней (невисокосный код)"