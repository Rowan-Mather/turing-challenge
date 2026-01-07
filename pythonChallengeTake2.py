'''
x = "g fmnc wms bgblr rpylqjyrc gr zw fylb. rfyrq ufyr amknsrcpq ypc dmp. bmgle gr gl zw fylb gq glcddgagclr ylb rfyr'q ufw rfgq rcvr gq qm jmle. sqgle qrpgle.kyicrpylq() gq pcamkkclbcb. lmu ynnjw ml rfc spj. "
x = list(x)
y = ''
for i in range(len(x)-1):
    #x[i] = chr(ord(x[i])+2)
    y = y+chr(ord(x[i])+2)

print(y)
'''
'''
x = "i\"hope\"you\"didnt\"tr{nsl{te\"it\"|y\"h{nd0\"th{ts\"wh{t\"computers\"{re\"for0\"doing\"it\"in\"|y\"h{nd\"is\"inefficient\"{nd\"th{t)s\"why\"this\"text\"is\"so\"long0\"using\"string0m{ketr{ns*+\"is\"recommended0\"now\"{pply\"on\"the\"url0"
y = "1234567890!£$%^&*(),./;[]{}:@\"#|+="
from string import maketrans
'''
'''
for i in range(len(y)-1):
    x = x.replace(y[i],"")
print(x)
'''
import urllib.request
url = "http://www.pythonchallenge.com/pc/def/linkedlist.php?nothing=12345"
filehandle = urllib.request.urlopen(url)
print(filehandle)
filehandle.close()
