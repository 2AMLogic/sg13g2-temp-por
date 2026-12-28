v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} -200 -200 0 0 {name=l1 lab=vdd}
C {devices/iopin.sym} -200 -160 0 0 {name=l2 lab=vss}
C {devices/opin.sym} -200 -120 0 0 {name=l3 lab=vref}
C {devices/opin.sym} -200 -80 0 0 {name=l3b lab=nbias}
T {Core: M1-M3 mirrors, npn13G2 Q1 (1x) / Q2 (8x), rppd R1 R2A R2B R3} 0 -260 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 -100 0 0 {name=M1
model=sg13_lv_pmos
w=20u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 -70 0 0 {name=l4 lab=na}
C {devices/lab_pin.sym} -20 -100 0 0 {name=l5 lab=vg}
C {devices/lab_pin.sym} 20 -130 0 0 {name=l6 lab=vdd}
C {devices/lab_pin.sym} 20 -100 0 0 {name=l7 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 200 -100 0 0 {name=M2
model=sg13_lv_pmos
w=20u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 220 -70 0 0 {name=l8 lab=nb}
C {devices/lab_pin.sym} 180 -100 0 0 {name=l9 lab=vg}
C {devices/lab_pin.sym} 220 -130 0 0 {name=l10 lab=vdd}
C {devices/lab_pin.sym} 220 -100 0 0 {name=l11 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 400 -100 0 0 {name=M3
model=sg13_lv_pmos
w=20u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 420 -70 0 0 {name=l12 lab=vref}
C {devices/lab_pin.sym} 380 -100 0 0 {name=l13 lab=vg}
C {devices/lab_pin.sym} 420 -130 0 0 {name=l14 lab=vdd}
C {devices/lab_pin.sym} 420 -100 0 0 {name=l15 lab=vdd}
C {sg13g2_pr/npn13G2.sym} 0 100 0 0 {name=Q1
model=npn13G2
Nx=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 70 0 0 {name=l16 lab=na}
C {devices/lab_pin.sym} -20 100 0 0 {name=l17 lab=na}
C {devices/lab_pin.sym} 20 130 0 0 {name=l18 lab=vss}
C {devices/lab_pin.sym} 20 100 0 0 {name=l19 lab=vss}
C {sg13g2_pr/rppd.sym} 100 100 0 0 {name=R2A
model=rppd
w=0.5e-6
l=1850u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 100 70 0 0 {name=l20 lab=na}
C {devices/lab_pin.sym} 100 130 0 0 {name=l21 lab=vss}
C {sg13g2_pr/rppd.sym} 200 0 0 0 {name=R1
model=rppd
w=0.5e-6
l=195u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 200 -30 0 0 {name=l22 lab=nb}
C {devices/lab_pin.sym} 200 30 0 0 {name=l23 lab=ne}
C {sg13g2_pr/npn13G2.sym} 200 100 0 0 {name=Q2
model=npn13G2
Nx=8
spiceprefix=X}
C {devices/lab_pin.sym} 220 70 0 0 {name=l24 lab=ne}
C {devices/lab_pin.sym} 180 100 0 0 {name=l25 lab=ne}
C {devices/lab_pin.sym} 220 130 0 0 {name=l26 lab=vss}
C {devices/lab_pin.sym} 220 100 0 0 {name=l27 lab=vss}
C {sg13g2_pr/rppd.sym} 300 100 0 0 {name=R2B
model=rppd
w=0.5e-6
l=1850u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 300 70 0 0 {name=l28 lab=nb}
C {devices/lab_pin.sym} 300 130 0 0 {name=l29 lab=vss}
C {sg13g2_pr/rppd.sym} 400 100 0 0 {name=R3
model=rppd
w=0.5e-6
l=780u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 400 70 0 0 {name=l30 lab=vref}
C {devices/lab_pin.sym} 400 130 0 0 {name=l31 lab=vss}
T {Error amplifier: NMOS pair, PMOS mirror load, mirrored tail; CC holds vg to vdd} 600 -260 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 600 -100 0 0 {name=MP1
model=sg13_lv_pmos
w=5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 620 -70 0 0 {name=l32 lab=nl}
C {devices/lab_pin.sym} 580 -100 0 0 {name=l33 lab=nl}
C {devices/lab_pin.sym} 620 -130 0 0 {name=l34 lab=vdd}
C {devices/lab_pin.sym} 620 -100 0 0 {name=l35 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 -100 0 0 {name=MP2
model=sg13_lv_pmos
w=5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 -70 0 0 {name=l36 lab=vg}
C {devices/lab_pin.sym} 780 -100 0 0 {name=l37 lab=nl}
C {devices/lab_pin.sym} 820 -130 0 0 {name=l38 lab=vdd}
C {devices/lab_pin.sym} 820 -100 0 0 {name=l39 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 600 50 0 0 {name=MNB
model=sg13_lv_nmos
w=8u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 620 20 0 0 {name=l40 lab=nl}
C {devices/lab_pin.sym} 580 50 0 0 {name=l41 lab=nb}
C {devices/lab_pin.sym} 620 80 0 0 {name=l42 lab=tail}
C {devices/lab_pin.sym} 620 50 0 0 {name=l43 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 50 0 0 {name=MNA
model=sg13_lv_nmos
w=8u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 20 0 0 {name=l44 lab=vg}
C {devices/lab_pin.sym} 780 50 0 0 {name=l45 lab=na}
C {devices/lab_pin.sym} 820 80 0 0 {name=l46 lab=tail}
C {devices/lab_pin.sym} 820 50 0 0 {name=l47 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 700 200 0 0 {name=MT
model=sg13_lv_nmos
w=4u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 720 170 0 0 {name=l48 lab=tail}
C {devices/lab_pin.sym} 680 200 0 0 {name=l49 lab=nbias}
C {devices/lab_pin.sym} 720 230 0 0 {name=l50 lab=vss}
C {devices/lab_pin.sym} 720 200 0 0 {name=l51 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 950 -100 0 0 {name=CC
model=cap_cmim
w=30e-6
l=30e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 950 -130 0 0 {name=l52 lab=vdd}
C {devices/lab_pin.sym} 950 -70 0 0 {name=l53 lab=vg}
T {Tail bias (MPC, MND) and startup: Q3 senses the npn current; MSUSW pulls vg low until Q1 conducts} 1100 -260 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 1100 -100 0 0 {name=MPC
model=sg13_lv_pmos
w=10u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1120 -70 0 0 {name=l54 lab=nbias}
C {devices/lab_pin.sym} 1080 -100 0 0 {name=l55 lab=vg}
C {devices/lab_pin.sym} 1120 -130 0 0 {name=l56 lab=vdd}
C {devices/lab_pin.sym} 1120 -100 0 0 {name=l57 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1100 50 0 0 {name=MND
model=sg13_lv_nmos
w=4u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1120 20 0 0 {name=l58 lab=nbias}
C {devices/lab_pin.sym} 1080 50 0 0 {name=l59 lab=nbias}
C {devices/lab_pin.sym} 1120 80 0 0 {name=l60 lab=vss}
C {devices/lab_pin.sym} 1120 50 0 0 {name=l61 lab=vss}
C {sg13g2_pr/npn13G2.sym} 1300 0 0 0 {name=Q3
model=npn13G2
Nx=1
spiceprefix=X}
C {devices/lab_pin.sym} 1320 -30 0 0 {name=l62 lab=su_c}
C {devices/lab_pin.sym} 1280 0 0 0 {name=l63 lab=na}
C {devices/lab_pin.sym} 1320 30 0 0 {name=l64 lab=vss}
C {devices/lab_pin.sym} 1320 0 0 0 {name=l65 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1300 -100 0 0 {name=MSP1
model=sg13_lv_pmos
w=4u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1320 -70 0 0 {name=l66 lab=su_c}
C {devices/lab_pin.sym} 1280 -100 0 0 {name=l67 lab=su_c}
C {devices/lab_pin.sym} 1320 -130 0 0 {name=l68 lab=vdd}
C {devices/lab_pin.sym} 1320 -100 0 0 {name=l69 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1450 -100 0 0 {name=MSP2
model=sg13_lv_pmos
w=8u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 -70 0 0 {name=l70 lab=su_s}
C {devices/lab_pin.sym} 1430 -100 0 0 {name=l71 lab=su_c}
C {devices/lab_pin.sym} 1470 -130 0 0 {name=l72 lab=vdd}
C {devices/lab_pin.sym} 1470 -100 0 0 {name=l73 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 50 0 0 {name=MSPD1
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 20 0 0 {name=l74 lab=su_s}
C {devices/lab_pin.sym} 1430 50 0 0 {name=l75 lab=vdd}
C {devices/lab_pin.sym} 1470 80 0 0 {name=l76 lab=su_m1}
C {devices/lab_pin.sym} 1470 50 0 0 {name=l77 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 150 0 0 {name=MSPD2
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 120 0 0 {name=l78 lab=su_m1}
C {devices/lab_pin.sym} 1430 150 0 0 {name=l79 lab=vdd}
C {devices/lab_pin.sym} 1470 180 0 0 {name=l80 lab=su_m2}
C {devices/lab_pin.sym} 1470 150 0 0 {name=l81 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 250 0 0 {name=MSPD3
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 220 0 0 {name=l82 lab=su_m2}
C {devices/lab_pin.sym} 1430 250 0 0 {name=l83 lab=vdd}
C {devices/lab_pin.sym} 1470 280 0 0 {name=l84 lab=su_m3}
C {devices/lab_pin.sym} 1470 250 0 0 {name=l85 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 350 0 0 {name=MSPD4
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 320 0 0 {name=l86 lab=su_m3}
C {devices/lab_pin.sym} 1430 350 0 0 {name=l87 lab=vdd}
C {devices/lab_pin.sym} 1470 380 0 0 {name=l88 lab=su_m4}
C {devices/lab_pin.sym} 1470 350 0 0 {name=l89 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 450 0 0 {name=MSPD5
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 420 0 0 {name=l90 lab=su_m4}
C {devices/lab_pin.sym} 1430 450 0 0 {name=l91 lab=vdd}
C {devices/lab_pin.sym} 1470 480 0 0 {name=l92 lab=su_m5}
C {devices/lab_pin.sym} 1470 450 0 0 {name=l93 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1450 550 0 0 {name=MSPD6
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1470 520 0 0 {name=l94 lab=su_m5}
C {devices/lab_pin.sym} 1430 550 0 0 {name=l95 lab=vdd}
C {devices/lab_pin.sym} 1470 580 0 0 {name=l96 lab=vss}
C {devices/lab_pin.sym} 1470 550 0 0 {name=l97 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 -100 0 0 {name=MSIP
model=sg13_lv_pmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 -70 0 0 {name=l98 lab=su_on}
C {devices/lab_pin.sym} 1580 -100 0 0 {name=l99 lab=su_s}
C {devices/lab_pin.sym} 1620 -130 0 0 {name=l100 lab=vdd}
C {devices/lab_pin.sym} 1620 -100 0 0 {name=l101 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 50 0 0 {name=MSIN
model=sg13_lv_nmos
w=0.5u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 20 0 0 {name=l102 lab=su_on}
C {devices/lab_pin.sym} 1580 50 0 0 {name=l103 lab=su_s}
C {devices/lab_pin.sym} 1620 80 0 0 {name=l104 lab=vss}
C {devices/lab_pin.sym} 1620 50 0 0 {name=l105 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1750 50 0 0 {name=MSUSW
model=sg13_lv_nmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1770 20 0 0 {name=l106 lab=vg}
C {devices/lab_pin.sym} 1730 50 0 0 {name=l107 lab=su_on}
C {devices/lab_pin.sym} 1770 80 0 0 {name=l108 lab=vss}
C {devices/lab_pin.sym} 1770 50 0 0 {name=l109 lab=vss}
