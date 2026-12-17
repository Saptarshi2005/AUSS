import sys; sys.path.insert(0,'/home/claude/cad/tools')
from schgen import Board
def build():
    b = Board('AUSS_PCB02_CIB', 'AUSS PCB-02 CIB (Controller & Interface Board)', 'A',
              [('pwr','Power entry and rails','pcb02_power.kicad_sch'),
               ('mcu','Teensy 4.1 carrier, I2C and debug','pcb02_mcu.kicad_sch'),
               ('sat','RockBLOCK, GNSS and waterline probe','pcb02_satcom.kicad_sch'),
               ('vbe','VBE driver interface','pcb02_vbe.kicad_sch')])
    A = b.add
    s='pwr'
    A('J201','MF12',{1:'+5V_CTRL',2:'+5V_CTRL',3:'GND',4:'GND',5:'I2C_SDA',6:'I2C_SCL',7:'GND',8:'+3V3_P',9:'INA_ALERT_N',10:'ACT_PWR_EN',11:'ACT_IMON',12:'EFUSE_FLT_N'},s)
    A('D201','SMAJ5.0A',{1:'+5V_CTRL',2:'GND'},s)
    A('C202','C_47u_10V',{1:'+5V_CTRL',2:'GND'},s)
    A('C203','C_100n_50V',{1:'+5V_CTRL',2:'GND'},s)
    A('FB202','FB_600R',{1:'+5V_CTRL',2:'+5V_T'},s,rot=90)
    A('C204','C_22u_10V',{1:'+5V_T',2:'GND'},s)
    A('U201','TLV75533',{1:'+5V_CTRL',2:'GND',3:'+5V_CTRL',5:'+3V3_P'},s)
    A('C205','C_1u_25V',{1:'+5V_CTRL',2:'GND'},s)
    A('C206','C_1u_25V',{1:'+3V3_P',2:'GND'},s)
    A('C207','C_100n_50V',{1:'+3V3_P',2:'GND'},s)
    A('TP201','TP',{1:'+5V_CTRL'},s,value='+5V_CTRL')
    A('TP202','TP',{1:'+3V3_P'},s,value='+3V3_P')
    A('TP209','TP_GND',{1:'GND'},s)
    A('TP210','TP_GND',{1:'GND'},s)
    b.notes['pwr'] = [
        "+5V_CTRL (4.98 V, <= 3 A) arrives from PCB-01 J105 through a straight-through 2x6 Micro-Fit harness.",
        "+5V_T feeds Teensy VIN through FB202. The Teensy VUSB-VIN pads MUST be cut so USB cannot back-feed +5V_CTRL.",
        "U201 TLV75533 provides +3V3_P (500 mA) for INA228 VS, I2C pull-ups, GNSS and clamps; Teensy 3V3 is not loaded externally."]
    s='mcu'
    T = {1:'GND',34:'GND',47:'GND',48:'+5V_T',15:'T_3V3',
         6:'VBE_PUMP_T',7:'VBE_VALVE_T',8:'ACT_PWR_EN_T',9:'SAT_RX_T',10:'SAT_TX_T',11:'SAT_ONOFF_CTL',12:'SAT_PWR_EN',
         36:'GNSS_TX3',37:'GNSS_RX3',40:'I2C_SDA',41:'I2C_SCL',42:'NETAV_T',44:'PROBE_EXC',45:'PROBE_ADC',
         16:'IMON_ADC',18:'INA_ALERT_N',19:'EFUSE_FLT_N',20:'DBG_RX7',21:'DBG_TX7',22:'DBG_GPIO1_T',23:'VBE_DIR_T',24:'DBG_GPIO2_T'}
    A('A201','TEENSY41',T,s,status='SOURCE-SPECIFIED MCU; carrier PROPOSED',fields={'Note':'Pins 2-5 (D0-D3, superseded Rev 7 ESC PWM/VN-100) intentionally unconnected'})
    A('TP211','WIREPAD',{1:'T_PROGRAM'},s,value='PGM')
    A('TP212','WIREPAD',{1:'T_ONOFF'},s,value='ON/OFF')
    A('J206','BOX10',{1:'T_PROGRAM',2:'T_ONOFF',3:'DBG_TX7',4:'DBG_RX7',5:'DBG_GPIO1',6:'DBG_GPIO2',7:'T_3V3',8:'GND',9:'GND',10:'GND'},s)
    A('R230','R_1k',{1:'DBG_GPIO1_T',2:'DBG_GPIO1'},s,rot=90)
    A('R231','R_1k',{1:'DBG_GPIO2_T',2:'DBG_GPIO2'},s,rot=90)
    A('JP201','SJ_closed',{1:'+3V3_P',2:'PU_SDA'},s)
    A('R220','R_2k2',{1:'PU_SDA',2:'I2C_SDA'},s,fields={'Note':'tr = 186 ns at 100 pF'})
    A('JP202','SJ_closed',{1:'+3V3_P',2:'PU_SCL'},s)
    A('R221','R_2k2',{1:'PU_SCL',2:'I2C_SCL'},s)
    A('R222','R_10k',{1:'+3V3_P',2:'INA_ALERT_N'},s)
    A('R223','R_10k',{1:'+3V3_P',2:'EFUSE_FLT_N'},s)
    A('R224','R_100R',{1:'ACT_PWR_EN_T',2:'ACT_PWR_EN'},s,rot=90)
    A('R225','R_1k',{1:'ACT_IMON',2:'IMON_ADC'},s,rot=90)
    A('D206','BAT54S',{1:'GND',2:'+3V3_P',3:'IMON_ADC'},s)
    A('J204','GH4',{1:'+3V3_P',2:'I2C_SCL',3:'I2C_SDA',4:'GND'},s,status='PROPOSED (D-24)')
    for ref,net in (('D212','I2C_SDA'),('D213','I2C_SCL')): A(ref,'PESD5V0S1BB',{1:net,2:'GND'},s)
    b.notes['mcu'] = [
        "Teensy 4.1 pin use per handbook Table 6.x. Pins D0-D3/Serial1 (superseded Rev 7 ESC PWM / VN-100) are deliberately left unconnected.",
        "PROGRAM and ON/OFF are on the Teensy end row, which is not socketed in Rev A: TP211/TP212 are wire-link pads (short wires to the Teensy pads).",
        "I2C pull-ups 2.2 k to +3V3_P; cut JP201/JP202 if an attached module already has strong pull-ups."]
    s='sat'
    A('U202','TPS22918',{1:'+5V_CTRL',2:'GND',3:'SAT_PWR_EN',4:'SAT_CT',5:'SAT_QOD',6:'+5V_SW'},s)
    A('C208','C_1u_25V',{1:'+5V_CTRL',2:'GND'},s)
    A('C209','C_10n_50V',{1:'SAT_CT',2:'GND'},s,fields={'Note':'rise ~26 ms at 5 V'})
    A('R227','R_100R_0805',{1:'SAT_QOD',2:'+5V_SW'},s,rot=90)
    A('R226','R_100k',{1:'+3V3_P',2:'SAT_PWR_EN'},s,fields={'Note':'Load switch ON by default'})
    A('FB201','FB_600R',{1:'+5V_SW',2:'+5V_SAT'},s,rot=90)
    A('C201','CP_470u_10V',{1:'+5V_SAT',2:'GND'},s,fields={'Note':'RockBLOCK burst reservoir at the board connector'})
    A('C210','C_100n_50V',{1:'+5V_SAT',2:'GND'},s)
    A('Q201','BSS138',{1:'SAT_ONOFF_CTL',2:'GND',3:'SAT_ONOFF'},s)
    A('R228','R_100k',{1:'SAT_ONOFF_CTL',2:'GND'},s)
    A('R202','R_100k',{1:'+5V_SAT',2:'SAT_ONOFF'},s,dnp=True,fields={'Note':'DNP: Rev F OnOff floats ON; leakage must stay < 1 uA'})
    A('R203','R_100R',{1:'SAT_TX_T',2:'SAT_TXD'},s,rot=90)
    A('R204','R_100R',{1:'SAT_RXD',2:'SAT_RX_T'},s,rot=90)
    A('R206','R_4k7',{1:'SAT_NETAV',2:'NETAV_T'},s,rot=90)
    A('D202','BAT54S',{1:'GND',2:'+3V3_P',3:'NETAV_T'},s)
    for ref,net in (('D207','SAT_TXD'),('D208','SAT_RXD'),('D209','SAT_NETAV')): A(ref,'PESD5V0S1BB',{1:net,2:'GND'},s)
    A('C215','C_100p_C0G',{1:'SAT_ONOFF',2:'GND'},s,fields={'Note':'No TVS on OnOff: a 5 V-class TVS at 4.98 V could leak > 1 uA and switch the modem off'})
    A('FB203','FB_600R',{1:'+3V3_P',2:'+3V3_GNSS'},s,rot=90,status='TBD (D-14)')
    A('C211','C_1u_25V',{1:'+3V3_GNSS',2:'GND'},s)
    A('R207','R_100R',{1:'GNSS_TXD',2:'GNSS_TX_P'},s,rot=90)
    A('R208','R_100R',{1:'GNSS_RX_P',2:'GNSS_RXD'},s,rot=90)
    A('R209','R_0R_jumper',{1:'GNSS_TX_P',2:'GNSS_RX3'},s,rot=90,status='Fitted: GNSS on Teensy Serial3 (D-14)')
    A('R210','R_0R_jumper',{1:'GNSS_TX3',2:'GNSS_RX_P'},s,rot=90,status='Fitted: GNSS on Teensy Serial3 (D-14)')
    A('R211','R_0R_jumper',{1:'GNSS_TX_P',2:'GNSS_TX_J'},s,rot=90,dnp=True,status='DNP: Jetson route option (D-14)')
    A('R212','R_0R_jumper',{1:'GNSS_RX_J',2:'GNSS_RX_P'},s,rot=90,dnp=True,status='DNP: Jetson route option (D-14)')
    for ref,net in (('D210','GNSS_TXD'),('D211','GNSS_RXD')): A(ref,'PESD5V0S1BB',{1:net,2:'GND'},s)
    A('J205','GH4',{1:'GND',2:'GNSS_TX_J',3:'GNSS_RX_J'},s,status='TBD (D-14)')
    A('R213','R_4k7',{1:'PROBE_EXC',2:'PROBE_S'},s,rot=90)
    A('C212','C_1u_25V',{1:'PROBE_S',2:'PROBE_A'},s,rot=90,fields={'Note':'DC block: no DC through electrodes'})
    A('C213','C_1u_25V',{1:'PROBE_B',2:'GND'},s)
    A('R214','R_1k',{1:'PROBE_S',2:'PROBE_ADC'},s,rot=90)
    A('D205','BAT54S',{1:'GND',2:'+3V3_P',3:'PROBE_ADC'},s)
    A('D203','PESD5V0S1BB',{1:'PROBE_A',2:'GND'},s)
    A('D204','PESD5V0S1BB',{1:'PROBE_B',2:'GND'},s)
    A('R215','R_0R',{1:'SHIELD_DRAIN',2:'GND'},s,rot=90,fields={'Note':'Shield drain bonded at PCB-02 only'})
    A('J202','MF14',{1:'+5V_SAT',2:'+5V_SAT',3:'GND',4:'GND',5:'SAT_TXD',6:'SAT_RXD',7:'SAT_ONOFF',8:'SAT_NETAV',9:'+3V3_GNSS',10:'GNSS_TXD',11:'GNSS_RXD',12:'SHIELD_DRAIN',13:'PROBE_A',14:'PROBE_B'},s,status='PROPOSED (mast harness)')
    A('TP203','TP',{1:'+5V_SAT'},s,value='+5V_SAT')
    A('TP204','TP',{1:'SAT_TXD'},s,value='SAT_TXD')
    A('TP205','TP',{1:'SAT_RXD'},s,value='SAT_RXD')
    A('TP206','TP',{1:'SAT_ONOFF'},s,value='ONOFF')
    A('TP207','TP',{1:'PROBE_S'},s,value='PROBE_S')
    b.notes['sat'] = [
        "RockBLOCK 9603 names are module-referenced: J202-5 SAT_TXD drives RB pin 6 (TXD input); J202-6 SAT_RXD comes from RB pin 1 (RXD output).",
        "OnOff (Rev F): floating = ON, below Vsupply-1.5 V = OFF. Q201 open-drain: Teensy D9 HIGH = modem OFF; D9 LOW/reset = ON.",
        "U202 lets firmware power-cycle the modem (D10 LOW = off). C201 470 uF reservoir sits at J202, not in the radome.",
        "RI is not carried on the 14-way mast connector in Rev A (no spare contact) - recorded as an open item for Rev B.",
        "GNSS: R209/R210 fitted = Teensy Serial3; R211/R212 DNP = Jetson via J205. Module and host undecided (D-14).",
        "Waterline probe: AC excitation through C212 (DC block), bidirectional ESD (D203/D204) because the electrodes swing below ground.",
        "Off-board UART/I2C lines use discrete bidirectional ESD diodes (PESD5V0S1BB) at the connector; OnOff uses only C215 100 pF (leakage limit)."]
    s='vbe'
    A('R216','R_100R',{1:'VBE_PUMP_T',2:'VBE_PUMP'},s,rot=90)
    A('R217','R_100k',{1:'VBE_PUMP',2:'GND'},s)
    A('R218','R_100R',{1:'VBE_VALVE_T',2:'VBE_VALVE'},s,rot=90)
    A('R219','R_100k',{1:'VBE_VALVE',2:'GND'},s)
    A('R229','R_100R',{1:'VBE_DIR_T',2:'VBE_DIR'},s,rot=90,dnp=True,status='DNP: reserved H-bridge DIR (SAT-EVR-07)')
    A('R232','R_100k',{1:'VBE_DIR',2:'GND'},s)
    A('F201','PTC_0A5',{1:'+5V_CTRL',2:'+5V_DRV'},s,rot=90)
    A('C214','C_1u_25V',{1:'+5V_DRV',2:'GND'},s)
    A('J203','GH6',{1:'+5V_DRV',2:'VBE_PUMP',3:'GND',4:'VBE_VALVE',5:'GND',6:'VBE_DIR'},s)
    for i in range(4): A('H20%d'%(i+1),'MH',{},s)
    for i in range(3): A('FID20%d'%(i+1),'FID',{},s)
    b.notes['vbe'] = [
        "VBE_PUMP (Teensy D4) and VBE_VALVE (D5) - pins fixed by MERH Table D.6. 100 k pull-downs here and again on PCB-03: open cable/reset = OFF.",
        "J203 -> PCB-03 J302 (JST-GH 6, 1:1). +5V_DRV powers the PCB-03 gate buffers through PTC F201."]
    b.root_notes = [
        "AUSS - Autonomous Underwater Surveillance Submarine\nPCB-02 CIB  Rev A  -  PROTOTYPE - ENGINEERING REVIEW REQUIRED\nNOT RELEASED FOR FABRICATION",
        "Function: Teensy 4.1 carrier (SATCOM + VBE controller only; thruster PWM stays on Pixhawk 6C/ArduSub), RockBLOCK 9603 power path and UART,\nGNSS route options, waterline probe front end, I2C bus with INA228 on PCB-01, VBE command outputs to PCB-03.",
        "Open decisions: D-14 (GNSS module/host), D-15 (probe), D-24 (I2C connector), mast connector and harness MPNs, RI routing (Rev B)."]
    return b
