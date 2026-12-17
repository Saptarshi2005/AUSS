import sys; sys.path.insert(0,'/home/claude/cad/tools')
from schgen import Board
def build():
    b = Board('AUSS_PCB01_EPDB', 'AUSS PCB-01 EPDB (Electronics Power Distribution & Monitoring)', 'A',
              [('input','Power input and reverse protection','pcb01_input.kicad_sch'),
               ('buck','5 V system regulator','pcb01_buck.kicad_sch'),
               ('efuse','Protected Jetson and actuator branches','pcb01_efuse.kicad_sch'),
               ('mon','Pack monitor and interfaces','pcb01_monitor.kicad_sch')])
    A = b.add
    # ---- input
    s='input'
    A('J101','XT60PW-M',{1:'GND',2:'VBAT_E'},s,status='PROPOSED (D-01 feed point)')
    A('D101','SMCJ18CA',{1:'VBAT_E',2:'GND'},s)
    A('C130','C_100n_50V',{1:'VBAT_E',2:'GND'},s)
    A('Q101','CSD18540Q5B',{1:'VBAT_E',2:'VBAT_E',3:'VBAT_E',4:'Q101_G',5:'VIN_PROT'},s)
    A('U101','LM74700-Q1',{1:'U101_VCAP',2:'GND',3:'VBAT_E',4:'VIN_PROT',5:'Q101_G',6:'VBAT_E'},s)
    A('C131','C_100n_50V',{1:'U101_VCAP',2:'VBAT_E'},s,fields={'Note':'VCAP to ANODE; >= 10 x Ciss(Q101)'})
    A('C101','CP_100u_35V',{1:'VIN_PROT',2:'GND'},s,fields={'Note':'ESR provides hot-plug damping; on protected side of Q101'})
    A('C132','C_100n_50V',{1:'VIN_PROT',2:'GND'},s)
    A('TP101','TP',{1:'VBAT_E'},s,value='VBAT_E')
    A('TP102','TP',{1:'VIN_PROT'},s,value='VIN_PROT')
    A('TP106','TP_GND',{1:'GND'},s)
    b.notes['input'] = [
        "PCB-01 input stage. J101 pad 1 = NEG, pad 2 = POS (AMASS XT60PW-M footprint silkscreen).",
        "D101 SMCJ18CA bidirectional TVS ahead of reverse protection: VRWM 18 V > 16.8 V; survives reverse battery.",
        "U101/Q101 ideal diode: Q101 source = VBAT_E (input), drain = VIN_PROT. EN tied to ANODE (always on).",
        "C101 100 uF electrolytic is on the protected side so a reversed battery cannot reverse-bias it.",
        "STATUS: PROPOSED - battery and fuse (D-01/D-02) unconfirmed. PROTOTYPE - ENGINEERING REVIEW REQUIRED."]
    # ---- buck
    s='buck'
    A('L101','XAL1010-103',{1:'VIN_PROT',2:'VIN_BUCK'},s,rot=90)
    A('C102','C_10u_50V',{1:'VIN_PROT',2:'GND'},s)
    A('C103','C_10u_50V',{1:'VIN_BUCK',2:'GND'},s)
    A('C104','C_10u_50V',{1:'VIN_BUCK',2:'GND'},s)
    A('C105','C_10u_50V',{1:'VIN_BUCK',2:'GND'},s)
    A('C109','CP_100u_35V',{1:'VIN_BUCK',2:'GND'},s,fields={'Note':'Damping for input pi-filter (Middlebrook); see calc C-04'})
    A('C106','C_100n_50V',{1:'VIN_BUCK',2:'GND'},s)
    A('U103','TPS54560B',{1:'BUCK_BOOT',2:'VIN_BUCK',3:'BUCK_EN',4:'BUCK_RT',5:'BUCK_FB',6:'BUCK_COMP',7:'GND',8:'BUCK_SW',9:'GND'},s)
    A('C113','C_100n_50V',{1:'BUCK_BOOT',2:'BUCK_SW'},s)
    A('R113','R_191k',{1:'BUCK_RT',2:'GND'},s,fields={'Note':'fsw = 92471*RT^-0.991 = 507 kHz'})
    A('R114','R_294k',{1:'VIN_BUCK',2:'BUCK_EN'},s)
    A('R115','R_38k3',{1:'BUCK_EN',2:'GND'},s,fields={'Note':'UVLO start 10.1 V / stop 9.1 V'})
    A('R109','R_52k3',{1:'+5V_SYS',2:'BUCK_FB'},s)
    A('R110','R_10k',{1:'BUCK_FB',2:'GND'},s,fields={'Note':'Vout = 0.8*(1+52.3/10) = 4.98 V'})
    A('R116','R_11k3',{1:'BUCK_COMP',2:'BUCK_CC'},s)
    A('C114','C_8n2_50V',{1:'BUCK_CC',2:'GND'},s)
    A('C115','C_56p_C0G',{1:'BUCK_COMP',2:'GND'},s)
    A('D102','B560C',{1:'BUCK_SW',2:'GND'},s)
    A('L102','XAL1010-103',{1:'BUCK_SW',2:'+5V_SYS'},s,rot=90)
    A('C107','C_47u_10V',{1:'+5V_SYS',2:'GND'},s)
    A('C108','C_47u_10V',{1:'+5V_SYS',2:'GND'},s)
    A('C116','C_100n_50V',{1:'+5V_SYS',2:'GND'},s)
    A('F101','F_3A',{1:'+5V_SYS',2:'+5V_CTRL'},s,rot=90)
    A('F102','F_2A',{1:'+5V_SYS',2:'+5V_AUX'},s,rot=90)
    A('R117','R_2k2',{1:'+5V_SYS',2:'LED5_A'},s)
    A('D103','LED_G',{1:'GND',2:'LED5_A'},s)
    A('TP103','TP',{1:'+5V_SYS'},s,value='+5V_SYS')
    A('TP113','TP_GND',{1:'GND'},s)
    b.notes['buck'] = [
        "TPS54560B non-synchronous buck: D102 catch diode is mandatory. fsw 507 kHz (R113 191k).",
        "Compensation R116/C114/C115 from TI datasheet procedure with Cout(eff) = 60 uF assumed (calc C-05); confirm by bench loop test V-06.",
        "L101 + C102..C105 input filter; C109 electrolytic (ESR) damps the filter resonance (calc C-04).",
        "F101 -> +5V_CTRL (PCB-02, <= 3 A); F102 -> +5V_AUX (Ethernet switch / Ping2 option, <= 2 A)."]
    # ---- efuse
    s='efuse'
    A('U104','TPS16630',{1:'VIN_PROT',2:'VIN_PROT',5:'VIN_PROT',6:'JET_UVLO',7:'JET_OVP',12:'JET_SHDN',11:'GND',17:'VBAT_JET',18:'VBAT_JET',13:'JET_IMON',14:'EFUSE_FLT_N',9:'JET_DVDT',10:'JET_ILIM',8:'GND',25:'GND'},s,status='PROVISIONAL (D-05 Jetson input)')
    A('C117','C_1u_50V',{1:'VIN_PROT',2:'GND'},s)
    A('C118','C_100n_50V',{1:'VIN_PROT',2:'GND'},s)
    A('R118','R_274k',{1:'VIN_PROT',2:'JET_UVLO'},s)
    A('R119','R_16k9',{1:'JET_UVLO',2:'JET_OVP'},s)
    A('R120','R_20k',{1:'JET_OVP',2:'GND'},s,fields={'Note':'UVLO 10.1/9.5 V, OVP 18.7/17.4 V'})
    A('R121','R_4k53',{1:'JET_ILIM',2:'GND'},s,fields={'Note':'ILIM = 18/4.53 = 3.97 A'})
    A('C119','C_22n_50V',{1:'JET_DVDT',2:'GND'},s)
    A('R122','R_16k9',{1:'JET_IMON',2:'GND'},s)
    A('R123','R_10k',{1:'JET_SHDN',2:'GND'},s,dnp=True,fields={'Note':'DNP: fit to hold Jetson branch off'})
    A('TP108','TP',{1:'JET_SHDN'},s,value='JET_SHDN')
    A('C120','C_10u_50V',{1:'VBAT_JET',2:'GND'},s)
    A('TP104','TP',{1:'VBAT_JET'},s,value='VBAT_JET')
    A('J103','MF4',{1:'VBAT_JET',2:'VBAT_JET',3:'GND',4:'GND'},s,status='PROPOSED')
    A('U105','TPS16630',{1:'VIN_PROT',2:'VIN_PROT',5:'VIN_PROT',6:'ACT_UVLO',7:'ACT_OVP',12:'ACT_PWR_EN',17:'V_ACT',18:'V_ACT',13:'ACT_IMON',14:'EFUSE_FLT_N',9:'ACT_DVDT',10:'ACT_ILIM',8:'GND',25:'GND'},s,status='PROVISIONAL (D-11/D-13)')
    A('C121','C_1u_50V',{1:'VIN_PROT',2:'GND'},s)
    A('C122','C_100n_50V',{1:'VIN_PROT',2:'GND'},s)
    A('R124','R_274k',{1:'VIN_PROT',2:'ACT_UVLO'},s)
    A('R125','R_16k9',{1:'ACT_UVLO',2:'ACT_OVP'},s)
    A('R126','R_20k',{1:'ACT_OVP',2:'GND'},s)
    A('R127','R_3k57',{1:'ACT_ILIM',2:'GND'},s,status='PROVISIONAL (D-11)',fields={'Note':'ILIM = 5.04 A placeholder until pump stall current is known'})
    A('C123','C_22n_50V',{1:'ACT_DVDT',2:'GND'},s)
    A('R128','R_16k9',{1:'ACT_IMON',2:'GND'},s,fields={'Note':'IMON 2.83 V at 6 A (gain 27.9 uA/A)'})
    A('R129','R_10k',{1:'ACT_PWR_EN',2:'GND'},s,fields={'Note':'10k (not 100k): SHDN sources ~10 uA'})
    A('C124','C_10u_50V',{1:'V_ACT',2:'GND'},s)
    A('D105','B560C',{1:'V_ACT',2:'GND'},s,fields={'Note':'Clamps negative OUT transient with inductive load'})
    A('TP105','TP',{1:'V_ACT'},s,value='V_ACT')
    A('TP107','TP',{1:'ACT_IMON'},s,value='ACT_IMON')
    A('J104','MF4',{1:'V_ACT',2:'V_ACT',3:'GND',4:'GND'},s,status='PROPOSED')
    A('TP114','TP_GND',{1:'GND'},s)
    b.notes['efuse'] = [
        "U104 (Jetson): MODE = GND auto-retry; OVP 18.7 V protects the 20 V carrier input; SHDN floats high internally (2.7 V typ) = ON.",
        "U105 (V_ACT): MODE open = latch-off; SHDN = ACT_PWR_EN from Teensy with R129 10k pull-down = OFF by default.",
        "~FLT of both eFuses wired-OR to EFUSE_FLT_N (pull-up on PCB-02). PGOOD unused.",
        "PROVISIONAL: U104 values depend on D-05; U105 ILIM depends on pump/valve currents (D-11/D-12) and V_ACT decision D-13."]
    # ---- monitor
    s='mon'
    A('J102','GH4',{1:'SENSE_P',2:'SENSE_N'},s,status='PROPOSED (D-08 shunt harness)')
    A('R111','R_10R_TF',{1:'SENSE_P',2:'INA_INP'},s,rot=90)
    A('R112','R_10R_TF',{1:'SENSE_N',2:'INA_INN'},s,rot=90)
    A('C110','C_100n_50V',{1:'INA_INP',2:'INA_INN'},s)
    A('U106','INA228',{1:'GND',2:'GND',3:'INA_ALERT_N',4:'I2C_SDA',5:'I2C_SCL',6:'+3V3_P',7:'GND',8:'INA_INN',9:'INA_INN',10:'INA_INP'},s)
    A('C125','C_100n_50V',{1:'+3V3_P',2:'GND'},s)
    A('J105','MF12',{1:'+5V_CTRL',2:'+5V_CTRL',3:'GND',4:'GND',5:'I2C_SDA',6:'I2C_SCL',7:'GND',8:'+3V3_P',9:'INA_ALERT_N',10:'ACT_PWR_EN',11:'ACT_IMON',12:'EFUSE_FLT_N'},s)
    A('J106','MF2',{1:'+5V_AUX',2:'GND'},s)
    A('C126','C_10u_50V',{1:'+5V_AUX',2:'GND'},s)
    A('TP115','TP_GND',{1:'GND'},s)
    for i in range(4): A('H10%d'%(i+1),'MH',{},s)
    for i in range(3): A('FID10%d'%(i+1),'FID',{},s)
    b.notes['mon'] = [
        "INA228 at I2C 0x40 (A0 = A1 = GND). Shunt RS1 (0.5 mOhm, off-board, between F1 and PM02) is Kelvin-sensed through J102.",
        "R111/R112 10 R 0.1 % + C110 100 nF: differential filter fc ~ 80 kHz, at the IC pins. VBUS taken from the filtered SENSE- side.",
        "Fusible links at the shunt end of the sense pair (off-board). Propulsion current never flows on this PCB.",
        "J105 -> PCB-02 J201 (straight-through 2x6 Micro-Fit harness). +3V3_P for INA228 VS comes from PCB-02."]
    b.root_notes = [
        "AUSS - Autonomous Underwater Surveillance Submarine\nPCB-01 EPDB  Rev A  -  PROTOTYPE - ENGINEERING REVIEW REQUIRED\nNOT RELEASED FOR FABRICATION",
        "Function: battery branch (4S Li-ion 11.2-16.8 V, F_E 15 A upstream) -> TVS + ideal-diode reverse protection -> 5 V 3 A buck,\nJetson eFuse (4 A, OVP 18.7 V), actuator eFuse (V_ACT, switchable), INA228 pack monitor (off-board 0.5 mOhm shunt).",
        "Source documents: AUSS-MERH-001 Rev 8.0 (master handbook) and AUSS-PCB-HB-001 Rev A (PCB handbook). Open decisions: D-01, D-02, D-05, D-08, D-11, D-13, D-20."]
    return b
