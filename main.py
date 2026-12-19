from rsacore import keygen
from rsacore import msgtonum , numtomsg
from rsacore import encrypt , decrypt 

bits = int(input("Enter the size of key in bits : "))
pubkey , pvtkey = keygen(bits)
n,e=pubkey
_,d=pvtkey 
print("Public key : ", pubkey)
print("Private key : ", pvtkey)

message = input("Enter your message : ")

mnum=msgtonum(message)

cnum=encrypt(mnum,pubkey)

print("Original message number:", mnum)
print("RSA modulus:", n)
print("Original number < modulus:", mnum < n)
print("Decrypted number:", cnum)
print("Numbers match:", mnum == cnum)

mnum1=decrypt(cnum,pvtkey)

decryptmes=numtomsg(mnum1)

print("Message : ",message)
print("Decrypted message : ",decryptmes)

print(mnum)
print(cnum)
print(mnum1)

print("Test passed : ",message==decryptmes)
