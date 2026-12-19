from rsacore import gcd,eea,modinverse,modexp,isprime,genprime,keygen

bits=int(input("Enter the key size in bits : "))
pubkey,pvtkey=keygen(bits)
n,e=pubkey
_,d=pvtkey
print("Public key : ", pubkey)
print("Private key : ", pvtkey)
print("Bit size of key : " , pubkey[0].bit_length())
p=next(i for i in range(2,n) if n%i==0)
q=n//p
phi=(p-1)*(q-1)
print("primes : ",p,q)
print("Totient : ",phi)
print("Public exp : ",e)
print("Private exp : ",d)
print("Modulus : ",n)
print("GCD check : ", gcd(e,phi))
print("Verification check :" , (e*d)%phi)



