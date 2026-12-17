import sys; sys.path.insert(0,'/home/claude/cad/tools')
from schgen import Board
def build():
    b = Board('AUSS_PCB03_VBED', 'AUSS PCB-03 VBED (VBE Actuator Driver)', 'A',
              [('pwr','Power entry and command interface','pcb03_power.kicad_sch'),
               ('drv','Pump and valve low-side drivers','pcb03_drivers.kicad_sch')])
    A = b.add
    s='pwr'
    A('J301','MF4',{1:'V_ACT',2:'V_ACT',3:'GND',4:'GND'},s)
    A('D301','SMBJ18A',{1:'V_ACT',2:'GND'},s)
    A('C301','C_10u_50V',{1:'V_ACT',2:'GND'},s)
    A('C302','C_10u_50V',{1:'V_ACT',2:'GND'},s)
    A('C303','CP_100u_35V',{1:'V_ACT',2:'GND'},s)
    A('C304','C_100n_50V',{1:'V_ACT',2:'GND'},s)
    A('J302','GH6',{1:'+5V_DRV',2:'VBE_PUMP',3:'GND',4:'VBE_VALVE',5:'GND',6:'VBE_DIR'},s)
    A('C305','C_1u_25V',{1:'+5V_DRV',2:'GND'},s)
    A('R307','R_100k',{1:'VBE_DIR',2:'GND'},s,fields={'Note':'Reserved DIR input terminated'})
    A('TP301','TP',{1:'V_ACT'},s,value='V_ACT')
    A('TP302','TP',{1:'+5V_DRV'},s,value='+5V_DRV')
    A('TP307','TP_GND',{1:'GND'},s)
    for i in range(4): A('H30%d'%(i+1),'MH',{},s)
    for i in range(3): A('FID30%d'%(i+1),'FID',{},s)
    b.notes['pwr'] = [
        "V_ACT from PCB-01 J104 (eFuse U105, OFF until firmware sets ACT_PWR_EN). V_ACT voltage open: D-13 (12 V coil on 16.8 V bus is 1.96x rated power).",
        "PCB-03 Rev A is valid ONLY for a unidirectional pump with passive return through the NC valve. If SAT-EVR-07 selects pumped return, this board is replaced (H-bridge)."]
    s='drv'
    A('U301','SN74LV1T125',{1:'GND',2:'VBE_PUMP',3:'GND',4:'PUMP_DRV',5:'+5V_DRV'},s)
    A('C306','C_100n_50V',{1:'+5V_DRV',2:'GND'},s)
    A('R301','R_100k',{1:'VBE_PUMP',2:'GND'},s)
    A('R302','R_10R',{1:'PUMP_DRV',2:'PUMP_G'},s,rot=90)
    A('R305','R_100k',{1:'PUMP_G',2:'GND'},s)
    A('Q301','CSD18540Q5B',{1:'GND',2:'GND',3:'GND',4:'PUMP_G',5:'PUMP_N'},s)
    A('D302','B560C',{1:'V_ACT',2:'PUMP_N'},s,fields={'Note':'Freewheel across pump'})
    A('J303','MF2',{1:'V_ACT',2:'PUMP_N'},s,status='TBD (D-11 pump current)')
    A('R308','R_1k',{1:'PUMP_DRV',2:'LEDP_A'},s)
    A('D305','LED_G',{1:'GND',2:'LEDP_A'},s,value='PUMP')
    A('U302','SN74LV1T125',{1:'GND',2:'VBE_VALVE',3:'GND',4:'VALVE_DRV',5:'+5V_DRV'},s)
    A('C307','C_100n_50V',{1:'+5V_DRV',2:'GND'},s)
    A('R303','R_100k',{1:'VBE_VALVE',2:'GND'},s)
    A('R304','R_10R',{1:'VALVE_DRV',2:'VALVE_G'},s,rot=90)
    A('R306','R_100k',{1:'VALVE_G',2:'GND'},s)
    A('Q302','CSD18540Q5B',{1:'GND',2:'GND',3:'GND',4:'VALVE_G',5:'VALVE_N'},s)
    A('D303','B560C',{1:'VCLAMP',2:'VALVE_N'},s)
    A('D304','1SMB5934B',{1:'VCLAMP',2:'V_ACT'},s,fields={'Note':'Diode + 24 V Zener fast decay; Vds pk = V_ACT + 24.7 V'})
    A('J304','MF2',{1:'V_ACT',2:'VALVE_N'},s,status='TBD (D-12 valve coil)')
    A('R309','R_1k',{1:'VALVE_DRV',2:'LEDV_A'},s)
    A('D306','LED_R',{1:'GND',2:'LEDV_A'},s,value='VALVE')
    A('TP303','TP',{1:'PUMP_N'},s,value='PUMP_N')
    A('TP304','TP',{1:'VALVE_N'},s,value='VALVE_N')
    A('TP305','TP',{1:'PUMP_G'},s,value='PUMP_G')
    A('TP306','TP',{1:'VALVE_G'},s,value='VALVE_G')
    A('TP308','TP_GND',{1:'GND'},s)
    b.notes['drv'] = [
        "SN74LV1T125 at VCC = 5 V accepts the 3.3 V command and drives the gate to 5 V (CSD18540Q5B Rds(on) <= 3.3 mOhm at 4.5 V).",
        "Safe states: reset / open cable / buffer unpowered -> gates pulled low (R301/R303 inputs, R305/R306 gates) -> pump OFF, NC valve closed.",
        "On/off control only (no PWM). Pump freewheel D302; valve clamp D303 + D304 (24 V Zener) for ~4x faster release than a plain diode."]
    b.root_notes = [
        "AUSS - Autonomous Underwater Surveillance Submarine\nPCB-03 VBED  Rev A  -  PROTOTYPE - ENGINEERING REVIEW REQUIRED\nNOT RELEASED FOR FABRICATION - BLOCKED BY SAT-EVR-07, D-11, D-12, D-13",
        "Function: two low-side channels (pump, NC solenoid valve) for the Variable Buoyancy Engine, commanded from PCB-02 (Teensy D4/D5)."]
    return b
