print("Hello World")

message = "Hi World" #creating variable

print(message) #printing variable

m = "Hello World! \nMy name is XX!" #\n is break line

print(m)

#rule 1: a variable name can only contain alpha-numeric characters and underscores
#rule 2: a variable name must start with a letter or the underscore
#rule 3: a variable name cannot contain spaces in it
#a variable is case sensitive

x, y, z = "Orange", "Banana", "Cherry" #Python allows you to assign multiple variables in one line

print(x, y, z)

a = b = c = "Mango" #Or assign the same values to multiple variables

print(a, b, c)

username = input("Enter your name:") #User input function to get user to type their response
print("Hi " + username)

name = input("Enter your name:")
hobby = input("Enter your hobby:")
game = input("Enter your favourite game:")

print("Hi " + name + ". You like to do " + hobby + " and play " + game + ".")

adjective = input("Please enter an adjective: ")
noun = input("Please enter a noun: ")
verb = input("Please enter a verb ending in -ed: ")

print("The " + adjective + " " + noun + " " + verb + " over the lazy brown dog.")
