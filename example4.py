def main():
    name = input ("What is your name? ")

    if name == "Kai":
        print(name , "is from CT")
    elif name == "Ryan":
        print (name , "is from CT")
    elif name == "Jack":
        print (name , "is from NY")
    else:
        print (name , "I don't know where", name, "is from")
    
main()
# should be match case but python is not yet updated to 3.10 on my computer