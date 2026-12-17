# AUSS PCB parts catalog.  key -> dict(sym=(lib,name) or ('AUSS',customname), fp='Lib:Footprint', mpn, mfr, desc, ds)
# Footprints are KiCad 7.0.11 library footprints unless prefixed AUSS_Lib (custom).
P = {}
def part(key, sym, fp, mpn, mfr, desc, ds="", value=None, ref=None):
    P[key] = dict(sym=sym, fp=fp, mpn=mpn, mfr=mfr, desc=desc, ds=ds, value=value or key, ref=ref)

R0603 = "Resistor_SMD:R_0603_1608Metric"
C0603 = "Capacitor_SMD:C_0603_1608Metric"
C0805 = "Capacitor_SMD:C_0805_2012Metric"
C1210 = "Capacitor_SMD:C_1210_3225Metric"
def res(val, mpn_val, tol="1%", fp=R0603, mpn=None, mfr="Yageo", desc=None):
    key = "R_" + val
    part(key, ("Device","R"), fp, mpn or "RC0603FR-07%sL" % mpn_val, mfr, desc or ("Resistor %s %s 0.1 W 0603 thick film" % (val, tol)), value=val, ref="R")
for v, m in [("0R","0R"),("10R","10R"),("100R","100R"),("1k","1K"),("2k2","2K2"),("4k7","4K7"),("10k","10K"),("100k","100K"),
             ("3k57","3K57"),("4k53","4K53"),("16k9","16K9"),("20k","20K"),("16k9","16K9"),("274k","274K"),
             ("52k3","52K3"),("191k","191K"),("294k","294K"),("38k3","38K3"),("11k3","11K3"),("2k2","2K2")]:
    res(v, m)
part("R_0R_jumper", ("Device","R"), R0603, "RC0603JR-070RL", "Yageo", "0 ohm link 0603 (GNSS route select)", value="0R", ref="R")
part("R_10R_TF", ("Device","R"), R0603, "RG1608P-100-B-T5", "Susumu", "Resistor 10R 0.1% 25 ppm thin film 0603 (INA228 sense filter)", value="10R 0.1%", ref="R")
part("R_100R_0805", ("Device","R"), "Resistor_SMD:R_0805_2012Metric", "RC0805FR-07100RL", "Yageo", "Resistor 100R 1% 0.125 W 0805 (QOD discharge)", value="100R", ref="R")

def cap(key, val, fp, mpn, desc, mfr="Murata"):
    part(key, ("Device","C"), fp, mpn, mfr, desc, value=val, ref="C")
cap("C_100n_50V", "100n", C0603, "GRM188R71H104KA93D", "MLCC 0.1 uF 50 V X7R 0603")
cap("C_10n_50V", "10n", C0603, "GRM188R71H103KA01D", "MLCC 10 nF 50 V X7R 0603")
cap("C_22n_50V", "22n", C0603, "GRM188R71H223KA01D", "MLCC 22 nF 50 V X7R 0603")
cap("C_8n2_50V", "8n2", C0603, "GRM188R71H822KA01D", "MLCC 8.2 nF 50 V X7R 0603")
cap("C_100p_C0G", "100p", C0603, "GRM1885C1H101JA01D", "MLCC 100 pF 50 V C0G 0603")
cap("C_56p_C0G", "56p", C0603, "GRM1885C1H560JA01D", "MLCC 56 pF 50 V C0G 0603")
cap("C_1u_25V", "1u", C0603, "GRM188R71E105KA12D", "MLCC 1 uF 25 V X7R 0603")
cap("C_1u_50V", "1u", C0805, "GRM21BR71H105KA12L", "MLCC 1 uF 50 V X7R 0805")
cap("C_10u_50V", "10u", C1210, "GRM32ER71H106KA12L", "MLCC 10 uF 50 V X7R 1210")
cap("C_47u_10V", "47u", C1210, "GRM32ER71A476KE15L", "MLCC 47 uF 10 V X7R 1210")
cap("C_22u_10V", "22u", C0805, "GRM21BR61A226ME44L", "MLCC 22 uF 10 V X5R 0805")
part("CP_100u_35V", ("Device","C_Polarized"), "Capacitor_SMD:CP_Elec_8x10.5", "EEE-FK1V101P", "Panasonic", "Al electrolytic 100 uF 35 V, FK series 8x10.2 mm (ESR damping)", value="100u 35V", ref="C")
part("CP_470u_10V", ("Device","C_Polarized"), "Capacitor_SMD:CP_Elec_8x10.5", "EEE-FK1A471P", "Panasonic", "Al electrolytic 470 uF 10 V, FK series 8x10.2 mm (RockBLOCK reservoir) - case code to verify", value="470u 10V", ref="C")

part("SMCJ18CA", ("Device","D_TVS"), "Diode_SMD:D_SMC", "SMCJ18CA", "Littelfuse", "TVS 1500 W, VRWM 18 V, bidirectional, SMC", ref="D")
part("SMBJ18A", ("Device","D_TVS"), "Diode_SMD:D_SMB", "SMBJ18A", "Littelfuse", "TVS 600 W, VRWM 18 V, unidirectional, SMB (symbol drawn bidirectional; pin 1 = cathode band)", ref="D")
part("SMAJ5.0A", ("Device","D_TVS"), "Diode_SMD:D_SMA", "SMAJ5.0A", "Littelfuse", "TVS 400 W, VRWM 5.0 V, unidirectional, SMA (pin 1 = cathode band)", ref="D")
part("PESD5V0S1BB", ("Device","D_TVS"), "Diode_SMD:D_SOD-523", "PESD5V0S1BB", "Nexperia", "ESD protection, bidirectional, 5 V, SOD-523", ref="D")
part("B560C", ("Device","D_Schottky"), "Diode_SMD:D_SMC", "B560C-13-F", "Diodes Inc.", "Schottky 60 V 5 A SMC", ref="D")
part("1SMB5934B", ("Device","D_Zener"), "Diode_SMD:D_SMB", "1SMB5934BT3G", "onsemi", "Zener 24 V 3 W SMB (valve fast-decay clamp)", ref="D")
part("BAT54S", ("Diode","BAT54S"), "Package_TO_SOT_SMD:SOT-23", "BAT54S,215", "Nexperia", "Dual series Schottky 30 V SOT-23 (input clamp)", ref="D")
part("LED_G", ("Device","LED"), "LED_SMD:LED_0603_1608Metric", "150060VS75000", "Wurth Elektronik", "LED green 0603", value="GRN", ref="D")
part("LED_R", ("Device","LED"), "LED_SMD:LED_0603_1608Metric", "150060RS75000", "Wurth Elektronik", "LED red 0603", value="RED", ref="D")

part("XAL1010-103", ("Device","L"), "Inductor_SMD:L_Coilcraft_XAL1010-XXX", "XAL1010-103MED", "Coilcraft", "Shielded power inductor 10 uH, Isat 17.5 A (30 %), DCR 14.8 mOhm max", value="10u", ref="L")
part("FB_600R", ("Device","FerriteBead"), "Inductor_SMD:L_1206_3216Metric", "BLM31PG601SN1L", "Murata", "Ferrite bead 600 R @100 MHz 1206 (current rating to verify >= 1.5 A)", value="600R", ref="FB")
part("F_3A", ("Device","Fuse"), "Fuse:Fuse_1206_3216Metric", "0466003.NR", "Littelfuse", "Fuse 3 A very fast acting 1206 (466 series)", value="3A", ref="F")
part("F_2A", ("Device","Fuse"), "Fuse:Fuse_1206_3216Metric", "0466002.NR", "Littelfuse", "Fuse 2 A very fast acting 1206 (466 series)", value="2A", ref="F")
part("PTC_0A5", ("Device","Polyfuse"), "Fuse:Fuse_1812_4532Metric", "MF-MSMF050-2", "Bourns", "PTC resettable fuse 0.5 A hold, 1812", value="0.5A", ref="F")

part("LM74700-Q1", ("Power_Management","LM74700"), "Package_TO_SOT_SMD:SOT-23-6", "LM74700QDBVRQ1", "Texas Instruments", "Ideal diode controller 3.2-65 V, -65 V reverse", "https://www.ti.com/lit/ds/symlink/lm74700-q1.pdf", ref="U")
part("CSD18540Q5B", ("Transistor_FET","CSD18540Q5B"), "Package_TO_SOT_SMD:TDSON-8-1", "CSD18540Q5B", "Texas Instruments", "N-MOSFET 60 V 2.2 mOhm SON 5x6 (land pattern: KiCad TDSON-8-1, verify vs TI)", "https://www.ti.com/lit/ds/symlink/csd18540q5b.pdf", ref="Q")
part("TPS54560B", ("Regulator_Switching","TPS54560BDDA"), "Package_SO:Texas_R-PDSO-G8_EP2.95x4.9mm_Mask2.4x3.1mm_ThermalVias", "TPS54560BDDAR", "Texas Instruments", "Buck converter 4.5-60 V 5 A non-synchronous, HSOP-8 PowerPAD", "https://www.ti.com/lit/ds/symlink/tps54560b.pdf", ref="U")
part("TPS16630", ("AUSS","TPS16630RGE"), "Package_DFN_QFN:Texas_RGE0024H_VQFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm_ThermalVias", "TPS16630RGER", "Texas Instruments", "eFuse 4.5-60 V 6 A, OVP, IMON, VQFN-24", "https://www.ti.com/lit/ds/symlink/tps1663.pdf", ref="U")
part("INA228", ("AUSS","INA228"), "Package_SO:VSSOP-10_3x3mm_P0.5mm", "INA228AIDGSR", "Texas Instruments", "85 V 20-bit power/energy/charge monitor, I2C, VSSOP-10", "https://www.ti.com/lit/ds/symlink/ina228.pdf", ref="U")
part("TLV75533", ("Regulator_Linear","TLV75533PDBV"), "Package_TO_SOT_SMD:SOT-23-5", "TLV75533PDBVR", "Texas Instruments", "LDO 3.3 V 500 mA SOT-23-5", "https://www.ti.com/lit/ds/symlink/tlv755p.pdf", ref="U")
part("TPS22918", ("AUSS","TPS22918DBV"), "Package_TO_SOT_SMD:SOT-23-6", "TPS22918DBVR", "Texas Instruments", "Load switch 1-5.5 V 2 A 52 mOhm, QOD, SOT-23-6", "https://www.ti.com/lit/ds/symlink/tps22918.pdf", ref="U")
part("BSS138", ("Transistor_FET","BSS138"), "Package_TO_SOT_SMD:SOT-23", "BSS138", "onsemi", "N-MOSFET 50 V 0.22 A SOT-23 (RockBLOCK OnOff open-drain)", ref="Q")
part("TPD4E05U06", ("Power_Protection","TPD4E05U06DQA"), "Package_SON:USON-10_2.5x1.0mm_P0.5mm", "TPD4E05U06DQAR", "Texas Instruments", "4-ch ESD array, 5.5 V, USON-10", "https://www.ti.com/lit/ds/symlink/tpd4e05u06.pdf", ref="U")
part("SN74LV1T125", ("Logic_LevelTranslator","SN74LV1T125DBV"), "Package_TO_SOT_SMD:SOT-23-5", "SN74LV1T125DBVR", "Texas Instruments", "Single buffer, 3-state, 1.8-5 V, 3.3 V-tolerant input at VCC 5 V, SOT-23-5", ref="U")
part("TEENSY41", ("AUSS","Teensy4.1_Carrier"), "AUSS_Lib:Teensy41_Socket_2x24_P2.54mm", "TEENSY41 (PJRC) + 2x Samtec SSW-124-01-T-S", "PJRC / Samtec", "Teensy 4.1 module on two 1x24 2.54 mm sockets", "https://www.pjrc.com/store/teensy41.html", value="Teensy 4.1", ref="A")

# connectors
part("XT60PW-M", ("Connector_Generic","Conn_01x02"), "Connector_AMASS:AMASS_XT60PW-M_1x02_P7.20mm_Horizontal", "XT60PW-M", "AMASS", "XT60 PCB male right-angle (pad 1 = NEG, pad 2 = POS per footprint silkscreen)", value="XT60PW-M", ref="J")
part("GH4", ("Connector_Generic","Conn_01x04"), "Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical", "BM04B-GHS-TBT", "JST", "JST-GH 4-pin vertical SMD header", value="GH-4", ref="J")
part("GH6", ("Connector_Generic","Conn_01x06"), "Connector_JST:JST_GH_BM06B-GHS-TBT_1x06-1MP_P1.25mm_Vertical", "BM06B-GHS-TBT", "JST", "JST-GH 6-pin vertical SMD header", value="GH-6", ref="J")
part("MF2", ("Connector_Generic","Conn_01x02"), "Connector_Molex:Molex_Micro-Fit_3.0_43045-0200_2x01_P3.00mm_Horizontal", "43045-0200", "Molex", "Micro-Fit 3.0 header 2 ckt right-angle", value="MicroFit-2", ref="J")
part("MF4", ("Connector_Generic","Conn_02x02_Top_Bottom"), "Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal", "43045-0400", "Molex", "Micro-Fit 3.0 header 2x2 right-angle", value="MicroFit-2x2", ref="J")
part("MF12", ("Connector_Generic","Conn_02x06_Top_Bottom"), "Connector_Molex:Molex_Micro-Fit_3.0_43045-1200_2x06_P3.00mm_Horizontal", "43045-1200", "Molex", "Micro-Fit 3.0 header 2x6 right-angle", value="MicroFit-2x6", ref="J")
part("MF14", ("Connector_Generic","Conn_02x07_Top_Bottom"), "Connector_Molex:Molex_Micro-Fit_3.0_43045-1400_2x07_P3.00mm_Horizontal", "43045-1400", "Molex", "Micro-Fit 3.0 header 2x7 right-angle", value="MicroFit-2x7", ref="J")
part("BOX10", ("Connector_Generic","Conn_02x05_Odd_Even"), "Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical", "61201021621", "Wurth Elektronik", "2x5 2.54 mm shrouded box header (debug)", value="DEBUG 2x5", ref="J")
part("TP", ("Connector","TestPoint"), "TestPoint:TestPoint_Keystone_5000-5004_Miniature", "5000", "Keystone", "Test point loop, miniature (5000 red / 5001 black for GND)", value="TP", ref="TP")
part("TP_GND", ("Connector","TestPoint"), "TestPoint:TestPoint_Keystone_5000-5004_Miniature", "5001", "Keystone", "Test point loop, miniature, black (GND)", value="GND", ref="TP")
part("WIREPAD", ("Connector","TestPoint"), "TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm", "-", "-", "Wire-link pad, plated 0.7 mm hole (no part fitted)", value="WIRE", ref="TP")
part("SJ_closed", ("Jumper","SolderJumper_2_Bridged"), "Jumper:SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm", "-", "-", "Solder jumper, bridged by default (cut to open)", value="SJ", ref="JP")
part("MH", ("Mechanical","MountingHole"), "MountingHole:MountingHole_3.2mm_M3", "-", "-", "M3 mounting hole, NPTH, 4 mm keep-out", value="M3", ref="H")
part("FID", ("Mechanical","Fiducial"), "Fiducial:Fiducial_1mm_Mask2mm", "-", "-", "Fiducial 1 mm, mask 2 mm", value="FID", ref="FID")
