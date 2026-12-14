#string slicing

text='python'
print(text[0:4])
print(text[::2])
print(text[0:4:2])
print(text[5::-1])

word='hello'
def pali(a):
    if a==a[8::-1]:
        print('palindrome')
    else:
        print('not')
pali(word)

