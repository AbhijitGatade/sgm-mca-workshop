# with open("info.txt", "w") as file:
#     file.write("Hello. Welcome to SGM - MCA Department")
#     file.close()

with open("info.txt", "r") as file:
    text = file.read()
    print(text)
    file.close()