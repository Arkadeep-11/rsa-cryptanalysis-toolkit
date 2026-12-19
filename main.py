from rsacore import keygen
from rsacore import msgtonum , numtomsg
from rsacore import encrypt , decrypt 
from rsacore import signature , verify

bits = int(input("Enter the size of key in bits : "))
pubkey , pvtkey = keygen(bits)
n,e=pubkey
_,d=pvtkey 
print("Public key : ", pubkey)
print("Private key : ", pvtkey)

message = input("Enter your message : ")

mnum=msgtonum(message)

cnum=encrypt(mnum,pubkey)

mnum1=decrypt(cnum,pvtkey)

decryptmes=numtomsg(mnum1)

print("Message : ",message)
print("Decrypted message : ",decryptmes)
print("Test passed : ",message==decryptmes)


msg=input("Enter message to sign : ")
msgnum=msgtonum(msg)
sign=signature(msgnum,pvtkey)
ver=verify(msgnum , sign , pubkey)

print("Signature : ",sign)
print("Verification : ",ver)