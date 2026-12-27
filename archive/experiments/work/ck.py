from r import *
t=draw(11,1,5500).rotate(90,expand=True)
t.crop((2440,260,4570,1180)).resize((1170,500)).save('work/sign.jpg')
t=draw(7,33,2850);t.crop((270,2150,1750,2430)).save('work/md.jpg')
t=draw(7,25,2700);t.crop((330,1340,1370,1840)).resize((820,390)).save('work/wr.jpg')
