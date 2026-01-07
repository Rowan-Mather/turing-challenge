from collections import Counter
file = open("C:/Users/rowan/Documents/Rowan/Coding/Python/PythonChallengeLvl2.txt","r")
x = file.read()
file.close()
print(Counter(x).most_common(100))

