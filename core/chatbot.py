
response_dict = {"hi": "Hi There!", "rainy": "Yes it is quite rainy today", "happy": "And why are you happy?", "lol": "Ha-ha! You're funny!"}



user_input = input('Type Message Here: ')

matched = False
for word in user_input.lower().strip(",").split(" "):
    if word in response_dict:
        matched = True
        print(response_dict[word])
        break
if not matched:
    print("Sorry, I didn't understand that..")
