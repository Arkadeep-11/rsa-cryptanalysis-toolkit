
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
 