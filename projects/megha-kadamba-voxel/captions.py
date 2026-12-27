"""python3 captions.py out.srt  -> romanised closed captions. Not burned in: tested, and the line lands on faces."""
import sys
L=[([('Rupara',.72),('to',1.38),('*srungara',1.6)],2.6),([('karuchhi',2.76),('*adhira',3.46)],4.4),([('Tu',4.7),('kou',4.92),('*Konarka',5.44)],6.02),([('mun',6.14),('*janiparena',6.44)],8.0),
([('*Alata',8.72),('tu',9.44),('naile',9.66)],10.45),([('pruthibi',10.72),('*mandara',11.44)],12.3),([('Tu',12.7),('kou',12.9),('*fagunate',13.42)],14.3),([('*bujhihuena',14.42)],15.6)]
def ch(t,e):L.append(([('Alo',t),('mora',t+.27),('*megha kadamba',t+.6)],e))
ch(15.83,17.5);L.append(([('Badhani',17.77),('mo',18.43),('mana',18.63),('*bega',19.15)],19.7));ch(19.83,21.6);L.append(([('O',21.83),('Oo',22.62),('Oo',23.18)],23.62));ch(23.82,25.55)
L.append(([('To',25.77),('saathe',25.93),('jodili',26.43),('*bhagya',27.17)],27.7));ch(27.87,29.6);L.append(([('O',29.83),('Oo',30.62),('Oo',31.2)],31.75))
T=lambda t:f'00:00:{int(t):02d},{round(t%1*1000):03d}'
open(sys.argv[1],'w').write('\n'.join(f"{i+1}\n{T(w[0][1]-.05)} --> {T(e)}\n{' '.join(x.lstrip('*') for x,_ in w)}\n" for i,(w,e) in enumerate(L)))
