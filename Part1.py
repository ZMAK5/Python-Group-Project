# Collect user inputs
user_name = input("Welcome to the Sanctuary of Destiny. Enter your full name: ")
favorite_color = input("What is the color that attracts you the most? ")
mystic_object = input("Name a mystic object that protects you: ")

birth_day = int(input("What is your birth day (1-31)? "))
lucky_number = int(input("Choose a lucky number (1-99): "))
mystic_choice = int(input("Enter 1 for Wisdom or 2 for Strength: "))
energy_level = int(input("On a scale of 1 to 10, what is your current energy level? "))
birth_year = int(input("What is your birth year (e.g., 1995)? "))

cosmic_factor = float(input("Enter your cosmic factor (a decimal number, e.g., 1.25): "))
luck_multiplier = float(input("Enter a luck multiplier (e.g., 0.8 or 1.5): "))

# Convert yes/no to boolean
has_amulet = input("Do you wear a protective amulet (yes/no)? ").lower() == "yes"

# Extra input
birth_month = int(input("What is your birth month (1-12)? "))

# Initialize results
lucky_year = 0
destiny_score_raw = 0.0
final_destiny_score = 0.0
amulet_bonus = 0.0

# Compute derived values
shift_factor = (birth_day + lucky_number + mystic_choice) // 10
lucky_year = 2025 + shift_factor
destiny_score_raw = (birth_day * cosmic_factor) + (energy_level / 10.0)
amulet_bonus = has_amulet * 5.0
final_destiny_score = (destiny_score_raw * luck_multiplier) + amulet_bonus

# Display summary
print("\n" + "="*60)
print(f"*** DESTINY PROPHECY FOR {user_name.upper()} ***")
print("="*60)
print(f"Your soul color is {favorite_color} and your protective object is the {mystic_object}.")
print(f"Your calculated Destiny Score is {final_destiny_score:.2f} points.")
print(f"Your luckiest year will be {lucky_year}, according to the alignment of your mystic choices.")
print(f"Amulet status: {has_amulet}. Applied bonus: {amulet_bonus:.1f} points.")
print(f"Factors used: Day {birth_day}, Lucky Number {lucky_number}, Cosmic Factor {cosmic_factor:.2f}.")
print("="*60)
print("May your path be guided by the stars.")
print("="*60)
