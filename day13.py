a = "!!Tanu !! Tanu"
# print(a.upper())
# print(a.lower())
# print(a.rstrip("!"))
# print(a.replace("Tanu", "Tanushre "))
# print(a.split(" "))

blogHeading = "introduction to js"
print(blogHeading.capitalize())

str1 = "Welcome to Console"
print(str1.center(50))

print(a.count("Tanu"))

str2 = "Welcome to the Console !!!"
print(str2.endswith("!!!"))
print(str2.endswith("to", 4, 10))

str3 = "He's name is Dan. He is an honest man."
print(str3.find("is"))
print(str3.find("ishhh"))

str4 = "WelcomeToTheConsole"
print(str4.isalnum()) #isalnum = check if the words are between A-Z, a-z and 0-9
print(str4.isalpha()) #isaplha = similar to isalnum but without checking numbers from 0-9

str5 = "hello world"
print(str5.islower())

str6 = "We wish you a Merry Christmas\n" #\n is not printable(hence it will be an error
print(str6.isprintable())

str7 = "    "#using Spacebar
str8 = "    "#using tab
print(str7.isspace())
print(str8.isspace())

str9 = "World Health Organization"
print(str9.istitle())

str10 = "To kill a Mocking Bird"
print(str10.istitle())

str11 = "Python is a Interpreted Language"
print(str11.startswith("Python"))

str12 = "Python is a Interpreted Language"
print(str12.swapcase())