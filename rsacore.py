
import random 

def gcd(a,b) :                        
    while b!=0 :
        a,b=b,a%b
    return abs(a)


def eea(a,b) :
    ro,r=a,b
    so,s=1,0
    to,t=0,1
    while r!=0 :
        q=ro//r
        ro,r=r,ro-q*r
        so,s=s,so-q*s
        to,t=t,to-q*t
    return ro,so,to   


def modinverse(a,m) :
    g,x,y=eea(a,m)
    if g!=1 :
        raise ValueError("Modular inverse does not exist")
    return x%m


def modexp(a,b,m) :
    if m<=0 :
        raise ValueError("Modulus must be positive")
    if b<0 :
        raise ValueError("Exponent must be non-negative")
    res=1
    a=a%m
    while b>0 :
        if b%2==1 :
            res=(res*a)%m
        a=(a*a)%m
        b=b//2
    return res%m


def isprime(n) :
    if n<2 :
        return False 
    rounds=40
    smallprimes=(2,3,5,7,11,13,17,19,23,29,31,37)
    for p in smallprimes :
        if n==p :
            return True
        if n%p==0 :
            return False
    d=n-1
    s=0
    while d%2==0 :
        d=d//2
        s=s+1
    for _ in range(rounds) :
        a=random.randint(2,n-2)
        x=modexp(a,d,n)
        if x==1 or x==n-1 :
            continue
        for _ in range(s-1) :
            x=(x*x)%n
            if x==n-1 :
                break
        else : return False
    return True


def genprime(bits) :
    if bits<2 :
        raise ValueError("Bit length must be atleast two")
    while True :
        t=random.getrandbits(bits)|1
        t=t|(1<<(bits-1))
        if isprime(t) :
            return t


def keygen(bits) :
    p=genprime(bits//2)
    q=genprime(bits-bits//2)
    while p==q :
        q=genprime(bits-bits//2)
    n=p*q;
    phi=(p-1)*(q-1)
    e=65537
    if e>=phi or gcd(e,phi)!=1 :
        while True :
            e=random.randint(3,phi-1)
            if gcd(e,phi)==1 :
               break
   
    d=modinverse(e,phi)
    publickey=(n,e)
    privatekey=(n,d)
    return publickey,privatekey


def msgtonum(message) :
    msgbyte=message.encode("utf-8")
    return int.from_bytes(msgbyte , byteorder = "big")


def numtomsg(number) :
    bytelen=(number.bit_length()+7)//8
    msgbyte=number.to_bytes(bytelen , byteorder = "big")
    return msgbyte.decode("utf-8")


def encrypt(messagenum,publickey) :
    n,e=publickey
    if messagenum<0 or messagenum>=n :
        raise ValueError("Message number should be between 0 and n-1.")
    return modexp(messagenum , e , n)


def decrypt(ciphernum,privatekey) :
    n,d=privatekey
    if ciphernum<0 or ciphernum>=n :
        raise ValueError("Ciphertext number must be between 0 and n-1.")
    return modexp(ciphernum , d , n)


def signature(messagenum,privatekey) :
    n,d=privatekey
    if messagenum<0 or messagenum>=n :
        raise ValueError("Message number must be between 0 and n-1")
    return modexp(messagenum , d , n)


def verify(messagenum , signaturenum , publickey) :
    n,e=publickey
    if messagenum<0 or messagenum>=n :
        return False
    if signaturenum<0 or signaturenum>=n :
        return False 
    recover=modexp(signaturenum , e , n)
    return recover==messagenum
