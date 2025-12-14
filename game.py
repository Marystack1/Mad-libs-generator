#Welcome the user
print("Welcome to the Mad Libs Generator")
print("Please enter the following words:")
print("_________________")

#collect words and store them in variables

noun = input("Enter a single noun (e.g., shoe, cat):")
verb_ing = input("Enter a verb ending in -ing (e.g., runnung , flying):")
adjectives = input("Enter an adjective(a describing word):")
place = input ("Enter a place (e.g., school , moon):")
exclamation = input("Enter an exclamation(e.g., Yikes , Oh Dear):")

print("_______________________________")

#Create the story using an f-string
madlib_story = f""