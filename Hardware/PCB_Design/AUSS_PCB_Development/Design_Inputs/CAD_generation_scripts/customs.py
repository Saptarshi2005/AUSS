import copy
from symgen import make_ic
from libsym import flat_symbol
from sexp import Sym as S, find
def renamed(lib, name, newname, value=None, desc=None, ds=None):
    s=flat_symbol(lib,name)
    s=copy.deepcopy(s); s[1]=newname
    for x in s:
        if isinstance(x,list) and x and x[0]=='symbol':
            x[1]=x[1].replace(name,newname,1)
        if isinstance(x,list) and x and x[0]=='property':
            if x[1]=='Value': x[2]=value or newname
            if x[1]=='ki_description' and desc: x[2]=desc
            if x[1]=='Datasheet' and ds: x[2]=ds
    # drop 'extends' leftovers if any
    return [x for x in s if not (isinstance(x,list) and x and x[0]=='extends')]
def customs():
    C={}
    C['TPS16630RGE']=make_ic('TPS16630RGE','U','Package_DFN_QFN:Texas_RGE0024H_VQFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm_ThermalVias',
        'https://www.ti.com/lit/ds/symlink/tps1663.pdf','TPS1663 60 V 6 A eFuse (TPS16630: OVP variant), VQFN-24 RGE. Pinout per TI datasheet Table 5-1.',
        left=[('1','IN','power_in'),('2','IN','passive'),('5','P_IN','power_in'),None,('6','UVLO','input'),('7','OVP','input'),('12','~{SHDN}','input'),('11','MODE','input')],
        right=[('17','OUT','power_out'),('18','OUT','passive'),None,('13','IMON','output'),('14','~{FLT}','open_collector'),('16','PGOOD','open_collector'),('9','dVdT','passive'),('10','ILIM','passive')],
        bottom=[('8','GND','power_in'),('25','EP','passive')],
        top=[(n,'NC','no_connect',True) for n in ['3','4','15','19','20','21','22','23','24']], width=15.24, kw="eFuse hot-swap")
    L=[('1','GND','power_in'),('2','D0/RX1','bidirectional'),('3','D1/TX1','bidirectional'),('4','D2','bidirectional'),('5','D3','bidirectional'),
       ('6','D4','bidirectional'),('7','D5','bidirectional'),('8','D6','bidirectional'),('9','D7/RX2','bidirectional'),('10','D8/TX2','bidirectional'),
       ('11','D9','bidirectional'),('12','D10','bidirectional'),('13','D11','bidirectional'),('14','D12','bidirectional'),('15','3V3','power_out'),
       ('16','D24/A10','bidirectional'),('17','D25/A11','bidirectional'),('18','D26/A12','bidirectional'),('19','D27/A13','bidirectional'),
       ('20','D28/RX7','bidirectional'),('21','D29/TX7','bidirectional'),('22','D30','bidirectional'),('23','D31','bidirectional'),('24','D32','bidirectional')]
    R=[('48','VIN','power_in'),('47','GND','power_in'),('46','3V3','power_out'),('45','D23/A9','bidirectional'),('44','D22/A8','bidirectional'),
       ('43','D21/A7','bidirectional'),('42','D20/A6','bidirectional'),('41','D19/SCL','bidirectional'),('40','D18/SDA','bidirectional'),
       ('39','D17','bidirectional'),('38','D16','bidirectional'),('37','D15/RX3','bidirectional'),('36','D14/TX3','bidirectional'),
       ('35','D13/LED','bidirectional'),('34','GND','power_in'),('33','D41','bidirectional'),('32','D40','bidirectional'),('31','D39','bidirectional'),
       ('30','D38','bidirectional'),('29','D37','bidirectional'),('28','D36','bidirectional'),('27','D35','bidirectional'),('26','D34','bidirectional'),('25','D33','bidirectional')]
    C['Teensy4.1_Carrier']=make_ic('Teensy4.1_Carrier','A','AUSS_Lib:Teensy41_Socket_2x24_P2.54mm','https://www.pjrc.com/store/teensy41.html',
        'PJRC Teensy 4.1 outer 2x24 pins (physical pin numbering 1-48, pin 1 = GND next to USB). End-row pads (VBAT/PROGRAM/ON-OFF) not socketed in Rev A.',
        left=L,right=R,width=20.32,kw="Teensy 4.1 MCU module")
    C['INA228']=renamed('Sensor_Energy','INA226','INA228','INA228','INA228 85 V 20-bit current/voltage/power/energy/charge monitor, I2C, VSSOP-10. Pinout identical to INA226 (verified vs TI INA228 datasheet DGS pin table).','https://www.ti.com/lit/ds/symlink/ina228.pdf')
    C['TPS22918DBV']=renamed('Power_Management','TPS22917DBV','TPS22918DBV','TPS22918DBV','TPS22918 1-5.5 V 2 A load switch with QOD, SOT-23-6. Pinout identical to TPS22917DBV (verified vs TI TPS22918 datasheet).','https://www.ti.com/lit/ds/symlink/tps22918.pdf')
    return C
