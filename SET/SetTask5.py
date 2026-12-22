# #we have 7 days sales data 3 time data morning,ev,noon
# data = {
#     "monday": {"morning": 1000, "noon": 1500, "evening": 2000},
#     "tuesday": {"morning": 1200, "noon": 1600, "evening": 2200},
#     "wednesday": {"morning": 1100, "noon": 1400, "evening": 2100},
#     "thursday": {"morning": 1300, "noon": 1700, "evening": 2300},
#     "friday": {"morning": 1400, "noon": 1800, "evening": 2400},
#     "saturday": {"morning": 1500, "noon": 1900, "evening": 2500},
#     "sunday": {"morning": 1600, "noon": 2000, "evening": 2600}
# }

# #find which day[monday,tue...] has heighest sales with easy logic
# # highest_sales_day = max(sales_data, key=lambda day: sum(sales_data[day].values()))
# # print("Day with highest sales:", highest_sales_day)


# # data = {
# #     "Monday": [10, 20, 30],
# #     "Tuesday": [50, 60, 70],
# #     "Wednesday": [20, 20, 20],
# #     "Thursday": [40, 40, 40],
# #     "Friday": [10, 80, 10],
# #     "Saturday": [100, 100, 100], # Highest!
# #     "Sun": [50, 50, 50]
# # }


# top = 0
# name = ""

# for day, sales in data.items():
      
#     total = sum(sales) 
      
#     if total > top:
#         top = total  
#         name = day    

# print("The winner is", name, "with", top)


data = {
    "monday": {"morning": 1000, "noon": 1500, "evening": 2000},
    "tuesday": {"morning": 1200, "noon": 1600, "evening": 2200},
    "wednesday": {"morning": 1100, "noon": 1400, "evening": 2100},
    "thursday": {"morning": 1300, "noon": 1700, "evening": 2300},
    "friday": {"morning": 1400, "noon": 1800, "evening": 2400},
    "saturday": {"morning": 1500, "noon": 1900, "evening": 2500},
    "sunday": {"morning": 1600, "noon": 2000, "evening": 2600}
}

top = 0
name = ""

for day, sales in data.items():
    
    total = sum(sales.values()) 
      
    if total > top:
        top = total  
        name = day    

print("The Highest is", name, "with", top)