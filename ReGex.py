#1
import re
txt1="United Kingdom"
x=re.search("Kingdom",txt1)
print(x)
print("\n#####################################")
#2
txt2="A 1"
b=re.findall("^[a-zA-Z] [0-9]$",txt2)
if b: 
    print("Yes")
else:
    print("No")
print("\n######################################")

#3
txt3="I love my cat. My cat is very cute."
a=re.findall("c.t",txt3)
print(a)
print("\n######################################")
#4
txt4="This is a sample text to find all the vowels in it."
c=re.findall("[aeiou]",txt4)
print(c)
print("\n######################################")
#5
txt5="Hello World My name is Eskendir"
c=re.search("Hello",txt5)
print(c.span())
print("\n######################################")
#6
txt6=("cat, caterpillar, category, scatter, concatenate")
f=re.findall("cat",txt6)
print(f)
print("\n######################################")
#7
txt7="The rain in Spain stays mainly in the plain."
g=re.split("\s",txt7)
print(g)
print("\n######################################")
#8
txt8="I think she is a good person"
l=re.sub("i","1",txt8)
print(l)
print("\n######################################")
#9
txt9="The quick brown fox jumps over the lazy dog"
t=re.match("The",txt9)
print(t)
print("\n######################################")
#10
txt10="Dog hate cats, because DOG is a dog and cat is a cat"
m=re.findall("dog",txt10,re.IGNORECASE)
print(m)
print("\n######################################")
#11
txt11="The rain in Spain stays mainly in the plain"
q=re.findall("ain",txt11,re.MULTILINE)
print(q)