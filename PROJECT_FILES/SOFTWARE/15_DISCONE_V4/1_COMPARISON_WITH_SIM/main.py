import re
import matplotlib.pyplot as plt
import skrf as rf

#MEAS = r'MEAS_DISCONE_S11_TOUCHSTONE.s1p'
MEAS = r'MEAS_DISCONE_S11_TOUCHSTONE_CUT_1GHZ.s1p'
SIM = r'SIM_DISCONE_S11_TOUCHSTONE.s1p'

for file in [MEAS,SIM]:
    with open(file, encoding='cp1252') as f:
        for line in f:
            print(line.rstrip())
            if re.search('#', line):
                break
            else:
                pass
    print('\n')

sedat_1 = rf.Network(MEAS)
sedat_6 = rf.Network(SIM)


sedat_1.plot_s_db(m=0,n=0) #S11
sedat_6.plot_s_db(m=0,n=0,linestyle = '--',linewidth = 3) #S11

plt.minorticks_on()
plt.grid(visible=True, which='major', color='black', linestyle='-')
plt.grid(visible=True, which='minor', color='grey', linestyle='--')
plt.show()


sedat_1.plot_s_smith(m=0,n=0) #S11
sedat_6.plot_s_smith(m=0,n=0,linestyle = '--',linewidth = 3) #S11

plt.minorticks_on()
plt.grid(visible=True, which='major', color='black', linestyle='-')
plt.grid(visible=True, which='minor', color='grey', linestyle='--')
plt.show()



