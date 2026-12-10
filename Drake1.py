import Drake2
a=float(input("avg rate of star formation in the galaxy:"))
b=float(input("the fraction of those stars that have planets:"))
c=float(input("the avg no. of planets that can potentially support life per star that has planets:"))
d=float(input("the fraction of planets that could support life where life actually develops:"))
e=float(input(" the fraction of planets where intelligent life develops :"))
f=float(input(" the fraction of civilisations that develop a tech that releases detectable signs ::"))
g=float(input("the length of time:"))
N=Drake2.multi(a,b,c,d,e,f,g)
print("the solution of the Drake equation as per inputted value is:",N)

