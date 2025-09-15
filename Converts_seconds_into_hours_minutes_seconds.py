
total_seconds = int(input("Enter total seconds: "))

# Calculate hours
hours = total_seconds // 3600

# Calculate remaining minutes
minutes = (total_seconds % 3600) // 60

# Calculate remaining seconds
seconds = total_seconds % 60

 
print(f"{total_seconds} seconds is equal to {hours} hours, {minutes} minutes, and {seconds} seconds.")
