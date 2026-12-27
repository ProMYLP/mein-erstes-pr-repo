# Probe ohne Stimme: laufen alle Geraeusche, Umgebungen und Musikstuecke? python3 mixtest.py
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re
s=open(ROOT+'/film/mix.py').read(); s=s.replace("exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())","exec(open(P+'mix_m.py').read())")
exec(compile(s,'mix.py','exec'))
import numpy as np
print('Ende',END,'Geraeusche',len(LOG)); sec=lambda b: np.sqrt((b[:int(END)*SR].reshape(int(END),SR,2)**2).mean((1,2)))+1e-7
D=lambda x: 20*np.log10(x)
x_,a_,m_=D(sec(X.b)),D(sec(A.b)),D(sec(M.b)); print('Spitzen X %.2f A %.2f M %.2f'%tuple(float(abs(b.b).max()) for b in (X,A,M)))
print('Musik je 10 s:',' '.join('%d'%m_[i:i+10].mean() for i in range(0,len(m_),10))); print('Umgebung je 10 s:',' '.join('%d'%a_[i:i+10].mean() for i in range(0,len(a_),10))); print('Geraeusche je 10 s (lauteste s):',' '.join('%d'%x_[i:i+10].max() for i in range(0,len(x_),10)))
