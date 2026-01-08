
while True:
    user_prompt = input("Choose color name: Green, Pink, Black, While Or exit")
    match user_prompt:
        case "Green":
            print("The color is green.")
        case "Pink":
            print("The color is Pink.")
        case "Black":
            print("The color is Black.")
        case "White":
            print("THe color name is White.")
        case "Exit":
            break

print("Bye!")