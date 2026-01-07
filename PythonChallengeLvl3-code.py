import re
file = open("C:/Users/rowan/Documents/Rowan/Coding/Python/PythonChallengeLvl3.txt","r")
x = file.read()
file.close()
print(''.join(re.findall('[^A-Z][A-Z]{3}([a-z])[A-Z]{3}[^A-Z]', x)))
