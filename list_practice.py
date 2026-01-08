# a = [1, 5, 8, 10, 0]
#
# b= a.sort()
#
# print(a)
#
# text = "Enter number: "
# num = input(text)
# nums = []
# while num != "":
#     nums.append(num)
#     num = input(text)
#
# print(nums)
# nums.sort()


text = "Enter the color name: "
color = input(text)
colors = []

while color != "":
    colors.append(color)
    color = input(text)

colors.sort()
print(colors)
print(len(colors))

