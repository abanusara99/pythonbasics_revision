# alphabets and numbers display like error by running with for looop
from string import digits, ascii_letters

for i in digits:
    for j in digits:
        for k in ascii_letters:
            for l in ascii_letters:
                print(i,j,k,l)
      