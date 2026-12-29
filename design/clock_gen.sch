v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} -300 -400 0 0 {name=pin0 lab=vdd}
C {devices/iopin.sym} -300 -360 0 0 {name=pin1 lab=vss}
C {devices/opin.sym} -300 -320 0 0 {name=pin2 lab=chop}
C {devices/opin.sym} -300 -280 0 0 {name=pin3 lab=p1}
C {devices/opin.sym} -300 -240 0 0 {name=pin4 lab=p2}
C {devices/opin.sym} -300 -200 0 0 {name=pin5 lab=p3}
T {Oscillator: five-stage capacitor-loaded ring R1-R5 (12.5 um MIM), buffer B0-B2 to osc} 0 0 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 200 0 0 {name=R1P
model=sg13_lv_pmos
w=0.30u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 230 0 0 {name=l1 lab=ro2}
C {devices/lab_pin.sym} -20 200 0 0 {name=l2 lab=ro1}
C {devices/lab_pin.sym} 20 170 0 0 {name=l3 lab=vdd}
C {devices/lab_pin.sym} 20 200 0 0 {name=l4 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 160 200 0 0 {name=R1N
model=sg13_lv_nmos
w=0.18u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 170 0 0 {name=l5 lab=ro2}
C {devices/lab_pin.sym} 140 200 0 0 {name=l6 lab=ro1}
C {devices/lab_pin.sym} 180 230 0 0 {name=l7 lab=vss}
C {devices/lab_pin.sym} 180 200 0 0 {name=l8 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 320 200 0 0 {name=RC1
model=cap_cmim
w=12.5e-6
l=12.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 320 170 0 0 {name=l9 lab=ro2}
C {devices/lab_pin.sym} 320 230 0 0 {name=l10 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 200 0 0 {name=R2P
model=sg13_lv_pmos
w=0.30u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 230 0 0 {name=l11 lab=ro3}
C {devices/lab_pin.sym} 460 200 0 0 {name=l12 lab=ro2}
C {devices/lab_pin.sym} 500 170 0 0 {name=l13 lab=vdd}
C {devices/lab_pin.sym} 500 200 0 0 {name=l14 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 200 0 0 {name=R2N
model=sg13_lv_nmos
w=0.15u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 170 0 0 {name=l15 lab=ro3}
C {devices/lab_pin.sym} 620 200 0 0 {name=l16 lab=ro2}
C {devices/lab_pin.sym} 660 230 0 0 {name=l17 lab=vss}
C {devices/lab_pin.sym} 660 200 0 0 {name=l18 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 800 200 0 0 {name=RC2
model=cap_cmim
w=12.5e-6
l=12.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 800 170 0 0 {name=l19 lab=ro3}
C {devices/lab_pin.sym} 800 230 0 0 {name=l20 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 200 0 0 {name=R3P
model=sg13_lv_pmos
w=0.30u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 230 0 0 {name=l21 lab=ro4}
C {devices/lab_pin.sym} 940 200 0 0 {name=l22 lab=ro3}
C {devices/lab_pin.sym} 980 170 0 0 {name=l23 lab=vdd}
C {devices/lab_pin.sym} 980 200 0 0 {name=l24 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 200 0 0 {name=R3N
model=sg13_lv_nmos
w=0.15u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 170 0 0 {name=l25 lab=ro4}
C {devices/lab_pin.sym} 1100 200 0 0 {name=l26 lab=ro3}
C {devices/lab_pin.sym} 1140 230 0 0 {name=l27 lab=vss}
C {devices/lab_pin.sym} 1140 200 0 0 {name=l28 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1280 200 0 0 {name=RC3
model=cap_cmim
w=12.5e-6
l=12.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1280 170 0 0 {name=l29 lab=ro4}
C {devices/lab_pin.sym} 1280 230 0 0 {name=l30 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 200 0 0 {name=R4P
model=sg13_lv_pmos
w=0.30u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 230 0 0 {name=l31 lab=ro5}
C {devices/lab_pin.sym} 1420 200 0 0 {name=l32 lab=ro4}
C {devices/lab_pin.sym} 1460 170 0 0 {name=l33 lab=vdd}
C {devices/lab_pin.sym} 1460 200 0 0 {name=l34 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 200 0 0 {name=R4N
model=sg13_lv_nmos
w=0.15u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 170 0 0 {name=l35 lab=ro5}
C {devices/lab_pin.sym} 1580 200 0 0 {name=l36 lab=ro4}
C {devices/lab_pin.sym} 1620 230 0 0 {name=l37 lab=vss}
C {devices/lab_pin.sym} 1620 200 0 0 {name=l38 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1760 200 0 0 {name=RC4
model=cap_cmim
w=12.5e-6
l=12.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1760 170 0 0 {name=l39 lab=ro5}
C {devices/lab_pin.sym} 1760 230 0 0 {name=l40 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1920 200 0 0 {name=R5P
model=sg13_lv_pmos
w=0.30u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1940 230 0 0 {name=l41 lab=ro1}
C {devices/lab_pin.sym} 1900 200 0 0 {name=l42 lab=ro5}
C {devices/lab_pin.sym} 1940 170 0 0 {name=l43 lab=vdd}
C {devices/lab_pin.sym} 1940 200 0 0 {name=l44 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2080 200 0 0 {name=R5N
model=sg13_lv_nmos
w=0.15u
l=12u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2100 170 0 0 {name=l45 lab=ro1}
C {devices/lab_pin.sym} 2060 200 0 0 {name=l46 lab=ro5}
C {devices/lab_pin.sym} 2100 230 0 0 {name=l47 lab=vss}
C {devices/lab_pin.sym} 2100 200 0 0 {name=l48 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 2240 200 0 0 {name=RC5
model=cap_cmim
w=12.5e-6
l=12.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2240 170 0 0 {name=l49 lab=ro1}
C {devices/lab_pin.sym} 2240 230 0 0 {name=l50 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2400 200 0 0 {name=B0P
model=sg13_lv_pmos
w=0.3u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2420 230 0 0 {name=l51 lab=ob0}
C {devices/lab_pin.sym} 2380 200 0 0 {name=l52 lab=ro1}
C {devices/lab_pin.sym} 2420 170 0 0 {name=l53 lab=vdd}
C {devices/lab_pin.sym} 2420 200 0 0 {name=l54 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2560 200 0 0 {name=B0N
model=sg13_lv_nmos
w=0.15u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2580 170 0 0 {name=l55 lab=ob0}
C {devices/lab_pin.sym} 2540 200 0 0 {name=l56 lab=ro1}
C {devices/lab_pin.sym} 2580 230 0 0 {name=l57 lab=vss}
C {devices/lab_pin.sym} 2580 200 0 0 {name=l58 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2720 200 0 0 {name=B1P
model=sg13_lv_pmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2740 230 0 0 {name=l59 lab=ob1}
C {devices/lab_pin.sym} 2700 200 0 0 {name=l60 lab=ob0}
C {devices/lab_pin.sym} 2740 170 0 0 {name=l61 lab=vdd}
C {devices/lab_pin.sym} 2740 200 0 0 {name=l62 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2880 200 0 0 {name=B1N
model=sg13_lv_nmos
w=0.5u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2900 170 0 0 {name=l63 lab=ob1}
C {devices/lab_pin.sym} 2860 200 0 0 {name=l64 lab=ob0}
C {devices/lab_pin.sym} 2900 230 0 0 {name=l65 lab=vss}
C {devices/lab_pin.sym} 2900 200 0 0 {name=l66 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 500 0 0 {name=B2P
model=sg13_lv_pmos
w=3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 530 0 0 {name=l67 lab=osc}
C {devices/lab_pin.sym} -20 500 0 0 {name=l68 lab=ob1}
C {devices/lab_pin.sym} 20 470 0 0 {name=l69 lab=vdd}
C {devices/lab_pin.sym} 20 500 0 0 {name=l70 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 160 500 0 0 {name=B2N
model=sg13_lv_nmos
w=1.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 470 0 0 {name=l71 lab=osc}
C {devices/lab_pin.sym} 140 500 0 0 {name=l72 lab=ob1}
C {devices/lab_pin.sym} 180 530 0 0 {name=l73 lab=vss}
C {devices/lab_pin.sym} 180 500 0 0 {name=l74 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 500 0 0 {name=BCP
model=sg13_lv_pmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 530 0 0 {name=l75 lab=oscb}
C {devices/lab_pin.sym} 300 500 0 0 {name=l76 lab=osc}
C {devices/lab_pin.sym} 340 470 0 0 {name=l77 lab=vdd}
C {devices/lab_pin.sym} 340 500 0 0 {name=l78 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 500 0 0 {name=BCN
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 470 0 0 {name=l79 lab=oscb}
C {devices/lab_pin.sym} 460 500 0 0 {name=l80 lab=osc}
C {devices/lab_pin.sym} 500 530 0 0 {name=l81 lab=vss}
C {devices/lab_pin.sym} 500 500 0 0 {name=l82 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 500 0 0 {name=TMP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 530 0 0 {name=l83 lab=tm}
C {devices/lab_pin.sym} 620 500 0 0 {name=l84 lab=oscb}
C {devices/lab_pin.sym} 660 470 0 0 {name=l85 lab=TMa}
C {devices/lab_pin.sym} 660 500 0 0 {name=l86 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 500 0 0 {name=TMP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 530 0 0 {name=l87 lab=TMa}
C {devices/lab_pin.sym} 780 500 0 0 {name=l88 lab=tq}
C {devices/lab_pin.sym} 820 470 0 0 {name=l89 lab=vdd}
C {devices/lab_pin.sym} 820 500 0 0 {name=l90 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 500 0 0 {name=TMN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 470 0 0 {name=l91 lab=tm}
C {devices/lab_pin.sym} 940 500 0 0 {name=l92 lab=tq}
C {devices/lab_pin.sym} 980 530 0 0 {name=l93 lab=TMb}
C {devices/lab_pin.sym} 980 500 0 0 {name=l94 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 500 0 0 {name=TMN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 470 0 0 {name=l95 lab=TMb}
C {devices/lab_pin.sym} 1100 500 0 0 {name=l96 lab=osc}
C {devices/lab_pin.sym} 1140 530 0 0 {name=l97 lab=vss}
C {devices/lab_pin.sym} 1140 500 0 0 {name=l98 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1280 500 0 0 {name=TMC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1280 470 0 0 {name=l99 lab=tm}
C {devices/lab_pin.sym} 1280 530 0 0 {name=l100 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 500 0 0 {name=TSP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 530 0 0 {name=l101 lab=ts}
C {devices/lab_pin.sym} 1420 500 0 0 {name=l102 lab=osc}
C {devices/lab_pin.sym} 1460 470 0 0 {name=l103 lab=TSa}
C {devices/lab_pin.sym} 1460 500 0 0 {name=l104 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 500 0 0 {name=TSP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 530 0 0 {name=l105 lab=TSa}
C {devices/lab_pin.sym} 1580 500 0 0 {name=l106 lab=tm}
C {devices/lab_pin.sym} 1620 470 0 0 {name=l107 lab=vdd}
C {devices/lab_pin.sym} 1620 500 0 0 {name=l108 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 500 0 0 {name=TSN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 470 0 0 {name=l109 lab=ts}
C {devices/lab_pin.sym} 1740 500 0 0 {name=l110 lab=tm}
C {devices/lab_pin.sym} 1780 530 0 0 {name=l111 lab=TSb}
C {devices/lab_pin.sym} 1780 500 0 0 {name=l112 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1920 500 0 0 {name=TSN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1940 470 0 0 {name=l113 lab=TSb}
C {devices/lab_pin.sym} 1900 500 0 0 {name=l114 lab=oscb}
C {devices/lab_pin.sym} 1940 530 0 0 {name=l115 lab=vss}
C {devices/lab_pin.sym} 1940 500 0 0 {name=l116 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 2080 500 0 0 {name=TSC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2080 470 0 0 {name=l117 lab=ts}
C {devices/lab_pin.sym} 2080 530 0 0 {name=l118 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2240 500 0 0 {name=TIP
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2260 530 0 0 {name=l119 lab=tq}
C {devices/lab_pin.sym} 2220 500 0 0 {name=l120 lab=ts}
C {devices/lab_pin.sym} 2260 470 0 0 {name=l121 lab=vdd}
C {devices/lab_pin.sym} 2260 500 0 0 {name=l122 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2400 500 0 0 {name=TIN
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2420 470 0 0 {name=l123 lab=tq}
C {devices/lab_pin.sym} 2380 500 0 0 {name=l124 lab=ts}
C {devices/lab_pin.sym} 2420 530 0 0 {name=l125 lab=vss}
C {devices/lab_pin.sym} 2420 500 0 0 {name=l126 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2560 500 0 0 {name=CHP
model=sg13_lv_pmos
w=4u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2580 530 0 0 {name=l127 lab=chop}
C {devices/lab_pin.sym} 2540 500 0 0 {name=l128 lab=ts}
C {devices/lab_pin.sym} 2580 470 0 0 {name=l129 lab=vdd}
C {devices/lab_pin.sym} 2580 500 0 0 {name=l130 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2720 500 0 0 {name=CHN
model=sg13_lv_nmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2740 470 0 0 {name=l131 lab=chop}
C {devices/lab_pin.sym} 2700 500 0 0 {name=l132 lab=ts}
C {devices/lab_pin.sym} 2740 530 0 0 {name=l133 lab=vss}
C {devices/lab_pin.sym} 2740 500 0 0 {name=l134 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2880 500 0 0 {name=CBP
model=sg13_lv_pmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2900 530 0 0 {name=l135 lab=chopb}
C {devices/lab_pin.sym} 2860 500 0 0 {name=l136 lab=chop}
C {devices/lab_pin.sym} 2900 470 0 0 {name=l137 lab=vdd}
C {devices/lab_pin.sym} 2900 500 0 0 {name=l138 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 800 0 0 {name=CBN
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 770 0 0 {name=l139 lab=chopb}
C {devices/lab_pin.sym} -20 800 0 0 {name=l140 lab=chop}
C {devices/lab_pin.sym} 20 830 0 0 {name=l141 lab=vss}
C {devices/lab_pin.sym} 20 800 0 0 {name=l142 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 800 0 0 {name=R1MP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 830 0 0 {name=l143 lab=r1m}
C {devices/lab_pin.sym} 140 800 0 0 {name=l144 lab=chop}
C {devices/lab_pin.sym} 180 770 0 0 {name=l145 lab=R1Ma}
C {devices/lab_pin.sym} 180 800 0 0 {name=l146 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 800 0 0 {name=R1MP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 830 0 0 {name=l147 lab=R1Ma}
C {devices/lab_pin.sym} 300 800 0 0 {name=l148 lab=r1d}
C {devices/lab_pin.sym} 340 770 0 0 {name=l149 lab=vdd}
C {devices/lab_pin.sym} 340 800 0 0 {name=l150 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 800 0 0 {name=R1MN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 770 0 0 {name=l151 lab=r1m}
C {devices/lab_pin.sym} 460 800 0 0 {name=l152 lab=r1d}
C {devices/lab_pin.sym} 500 830 0 0 {name=l153 lab=R1Mb}
C {devices/lab_pin.sym} 500 800 0 0 {name=l154 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 800 0 0 {name=R1MN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 770 0 0 {name=l155 lab=R1Mb}
C {devices/lab_pin.sym} 620 800 0 0 {name=l156 lab=chopb}
C {devices/lab_pin.sym} 660 830 0 0 {name=l157 lab=vss}
C {devices/lab_pin.sym} 660 800 0 0 {name=l158 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 800 800 0 0 {name=R1MC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 800 770 0 0 {name=l159 lab=r1m}
C {devices/lab_pin.sym} 800 830 0 0 {name=l160 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 800 0 0 {name=R2MP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 830 0 0 {name=l161 lab=r2m}
C {devices/lab_pin.sym} 940 800 0 0 {name=l162 lab=chop}
C {devices/lab_pin.sym} 980 770 0 0 {name=l163 lab=R2Ma}
C {devices/lab_pin.sym} 980 800 0 0 {name=l164 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 800 0 0 {name=R2MP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 830 0 0 {name=l165 lab=R2Ma}
C {devices/lab_pin.sym} 1100 800 0 0 {name=l166 lab=r1q}
C {devices/lab_pin.sym} 1140 770 0 0 {name=l167 lab=vdd}
C {devices/lab_pin.sym} 1140 800 0 0 {name=l168 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 800 0 0 {name=R2MN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 770 0 0 {name=l169 lab=r2m}
C {devices/lab_pin.sym} 1260 800 0 0 {name=l170 lab=r1q}
C {devices/lab_pin.sym} 1300 830 0 0 {name=l171 lab=R2Mb}
C {devices/lab_pin.sym} 1300 800 0 0 {name=l172 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 800 0 0 {name=R2MN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 770 0 0 {name=l173 lab=R2Mb}
C {devices/lab_pin.sym} 1420 800 0 0 {name=l174 lab=chopb}
C {devices/lab_pin.sym} 1460 830 0 0 {name=l175 lab=vss}
C {devices/lab_pin.sym} 1460 800 0 0 {name=l176 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1600 800 0 0 {name=R2MC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1600 770 0 0 {name=l177 lab=r2m}
C {devices/lab_pin.sym} 1600 830 0 0 {name=l178 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 800 0 0 {name=R3MP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 830 0 0 {name=l179 lab=r3m}
C {devices/lab_pin.sym} 1740 800 0 0 {name=l180 lab=chop}
C {devices/lab_pin.sym} 1780 770 0 0 {name=l181 lab=R3Ma}
C {devices/lab_pin.sym} 1780 800 0 0 {name=l182 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1920 800 0 0 {name=R3MP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1940 830 0 0 {name=l183 lab=R3Ma}
C {devices/lab_pin.sym} 1900 800 0 0 {name=l184 lab=r2q}
C {devices/lab_pin.sym} 1940 770 0 0 {name=l185 lab=vdd}
C {devices/lab_pin.sym} 1940 800 0 0 {name=l186 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2080 800 0 0 {name=R3MN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2100 770 0 0 {name=l187 lab=r3m}
C {devices/lab_pin.sym} 2060 800 0 0 {name=l188 lab=r2q}
C {devices/lab_pin.sym} 2100 830 0 0 {name=l189 lab=R3Mb}
C {devices/lab_pin.sym} 2100 800 0 0 {name=l190 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 2240 800 0 0 {name=R3MN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2260 770 0 0 {name=l191 lab=R3Mb}
C {devices/lab_pin.sym} 2220 800 0 0 {name=l192 lab=chopb}
C {devices/lab_pin.sym} 2260 830 0 0 {name=l193 lab=vss}
C {devices/lab_pin.sym} 2260 800 0 0 {name=l194 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 2400 800 0 0 {name=R3MC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2400 770 0 0 {name=l195 lab=r3m}
C {devices/lab_pin.sym} 2400 830 0 0 {name=l196 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2560 800 0 0 {name=NR1P1
model=sg13_lv_pmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2580 830 0 0 {name=l197 lab=r1da}
C {devices/lab_pin.sym} 2540 800 0 0 {name=l198 lab=r2q}
C {devices/lab_pin.sym} 2580 770 0 0 {name=l199 lab=vdd}
C {devices/lab_pin.sym} 2580 800 0 0 {name=l200 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 2720 800 0 0 {name=NR1P2
model=sg13_lv_pmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2740 830 0 0 {name=l201 lab=r1d}
C {devices/lab_pin.sym} 2700 800 0 0 {name=l202 lab=r1q}
C {devices/lab_pin.sym} 2740 770 0 0 {name=l203 lab=r1da}
C {devices/lab_pin.sym} 2740 800 0 0 {name=l204 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2880 800 0 0 {name=NR1N1
model=sg13_lv_nmos
w=0.5u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2900 770 0 0 {name=l205 lab=r1d}
C {devices/lab_pin.sym} 2860 800 0 0 {name=l206 lab=r1q}
C {devices/lab_pin.sym} 2900 830 0 0 {name=l207 lab=vss}
C {devices/lab_pin.sym} 2900 800 0 0 {name=l208 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 1100 0 0 {name=NR1N2
model=sg13_lv_nmos
w=0.5u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1070 0 0 {name=l209 lab=r1d}
C {devices/lab_pin.sym} -20 1100 0 0 {name=l210 lab=r2q}
C {devices/lab_pin.sym} 20 1130 0 0 {name=l211 lab=vss}
C {devices/lab_pin.sym} 20 1100 0 0 {name=l212 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1100 0 0 {name=R1SP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1130 0 0 {name=l213 lab=r1q}
C {devices/lab_pin.sym} 140 1100 0 0 {name=l214 lab=chopb}
C {devices/lab_pin.sym} 180 1070 0 0 {name=l215 lab=R1Sa}
C {devices/lab_pin.sym} 180 1100 0 0 {name=l216 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 1100 0 0 {name=R1SP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1130 0 0 {name=l217 lab=R1Sa}
C {devices/lab_pin.sym} 300 1100 0 0 {name=l218 lab=r1m}
C {devices/lab_pin.sym} 340 1070 0 0 {name=l219 lab=vdd}
C {devices/lab_pin.sym} 340 1100 0 0 {name=l220 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1100 0 0 {name=R1SN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1070 0 0 {name=l221 lab=r1q}
C {devices/lab_pin.sym} 460 1100 0 0 {name=l222 lab=r1m}
C {devices/lab_pin.sym} 500 1130 0 0 {name=l223 lab=R1Sb}
C {devices/lab_pin.sym} 500 1100 0 0 {name=l224 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1100 0 0 {name=R1SN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1070 0 0 {name=l225 lab=R1Sb}
C {devices/lab_pin.sym} 620 1100 0 0 {name=l226 lab=chop}
C {devices/lab_pin.sym} 660 1130 0 0 {name=l227 lab=vss}
C {devices/lab_pin.sym} 660 1100 0 0 {name=l228 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 800 1100 0 0 {name=R1SC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 800 1070 0 0 {name=l229 lab=r1q}
C {devices/lab_pin.sym} 800 1130 0 0 {name=l230 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 1100 0 0 {name=R2SP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1130 0 0 {name=l231 lab=r2q}
C {devices/lab_pin.sym} 940 1100 0 0 {name=l232 lab=chopb}
C {devices/lab_pin.sym} 980 1070 0 0 {name=l233 lab=R2Sa}
C {devices/lab_pin.sym} 980 1100 0 0 {name=l234 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1100 0 0 {name=R2SP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1130 0 0 {name=l235 lab=R2Sa}
C {devices/lab_pin.sym} 1100 1100 0 0 {name=l236 lab=r2m}
C {devices/lab_pin.sym} 1140 1070 0 0 {name=l237 lab=vdd}
C {devices/lab_pin.sym} 1140 1100 0 0 {name=l238 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 1100 0 0 {name=R2SN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1070 0 0 {name=l239 lab=r2q}
C {devices/lab_pin.sym} 1260 1100 0 0 {name=l240 lab=r2m}
C {devices/lab_pin.sym} 1300 1130 0 0 {name=l241 lab=R2Sb}
C {devices/lab_pin.sym} 1300 1100 0 0 {name=l242 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 1100 0 0 {name=R2SN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1070 0 0 {name=l243 lab=R2Sb}
C {devices/lab_pin.sym} 1420 1100 0 0 {name=l244 lab=chop}
C {devices/lab_pin.sym} 1460 1130 0 0 {name=l245 lab=vss}
C {devices/lab_pin.sym} 1460 1100 0 0 {name=l246 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1600 1100 0 0 {name=R2SC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1600 1070 0 0 {name=l247 lab=r2q}
C {devices/lab_pin.sym} 1600 1130 0 0 {name=l248 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 1100 0 0 {name=R3SP1
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 1130 0 0 {name=l249 lab=r3q}
C {devices/lab_pin.sym} 1740 1100 0 0 {name=l250 lab=chopb}
C {devices/lab_pin.sym} 1780 1070 0 0 {name=l251 lab=R3Sa}
C {devices/lab_pin.sym} 1780 1100 0 0 {name=l252 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1920 1100 0 0 {name=R3SP2
model=sg13_lv_pmos
w=0.6u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1940 1130 0 0 {name=l253 lab=R3Sa}
C {devices/lab_pin.sym} 1900 1100 0 0 {name=l254 lab=r3m}
C {devices/lab_pin.sym} 1940 1070 0 0 {name=l255 lab=vdd}
C {devices/lab_pin.sym} 1940 1100 0 0 {name=l256 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2080 1100 0 0 {name=R3SN1
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2100 1070 0 0 {name=l257 lab=r3q}
C {devices/lab_pin.sym} 2060 1100 0 0 {name=l258 lab=r3m}
C {devices/lab_pin.sym} 2100 1130 0 0 {name=l259 lab=R3Sb}
C {devices/lab_pin.sym} 2100 1100 0 0 {name=l260 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 2240 1100 0 0 {name=R3SN2
model=sg13_lv_nmos
w=0.3u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2260 1070 0 0 {name=l261 lab=R3Sb}
C {devices/lab_pin.sym} 2220 1100 0 0 {name=l262 lab=chop}
C {devices/lab_pin.sym} 2260 1130 0 0 {name=l263 lab=vss}
C {devices/lab_pin.sym} 2260 1100 0 0 {name=l264 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 2400 1100 0 0 {name=R3SC
model=cap_cmim
w=4.5e-6
l=4.5e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2400 1070 0 0 {name=l265 lab=r3q}
C {devices/lab_pin.sym} 2400 1130 0 0 {name=l266 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2560 1100 0 0 {name=P1AP
model=sg13_lv_pmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2580 1130 0 0 {name=l267 lab=p1a}
C {devices/lab_pin.sym} 2540 1100 0 0 {name=l268 lab=r1q}
C {devices/lab_pin.sym} 2580 1070 0 0 {name=l269 lab=vdd}
C {devices/lab_pin.sym} 2580 1100 0 0 {name=l270 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 2720 1100 0 0 {name=P1AN
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2740 1070 0 0 {name=l271 lab=p1a}
C {devices/lab_pin.sym} 2700 1100 0 0 {name=l272 lab=r1q}
C {devices/lab_pin.sym} 2740 1130 0 0 {name=l273 lab=vss}
C {devices/lab_pin.sym} 2740 1100 0 0 {name=l274 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 2880 1100 0 0 {name=P1BP
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2900 1130 0 0 {name=l275 lab=p1}
C {devices/lab_pin.sym} 2860 1100 0 0 {name=l276 lab=p1a}
C {devices/lab_pin.sym} 2900 1070 0 0 {name=l277 lab=vdd}
C {devices/lab_pin.sym} 2900 1100 0 0 {name=l278 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 1400 0 0 {name=P1BN
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1370 0 0 {name=l279 lab=p1}
C {devices/lab_pin.sym} -20 1400 0 0 {name=l280 lab=p1a}
C {devices/lab_pin.sym} 20 1430 0 0 {name=l281 lab=vss}
C {devices/lab_pin.sym} 20 1400 0 0 {name=l282 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1400 0 0 {name=P2AP
model=sg13_lv_pmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1430 0 0 {name=l283 lab=p2a}
C {devices/lab_pin.sym} 140 1400 0 0 {name=l284 lab=r2q}
C {devices/lab_pin.sym} 180 1370 0 0 {name=l285 lab=vdd}
C {devices/lab_pin.sym} 180 1400 0 0 {name=l286 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1400 0 0 {name=P2AN
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1370 0 0 {name=l287 lab=p2a}
C {devices/lab_pin.sym} 300 1400 0 0 {name=l288 lab=r2q}
C {devices/lab_pin.sym} 340 1430 0 0 {name=l289 lab=vss}
C {devices/lab_pin.sym} 340 1400 0 0 {name=l290 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 1400 0 0 {name=P2BP
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1430 0 0 {name=l291 lab=p2}
C {devices/lab_pin.sym} 460 1400 0 0 {name=l292 lab=p2a}
C {devices/lab_pin.sym} 500 1370 0 0 {name=l293 lab=vdd}
C {devices/lab_pin.sym} 500 1400 0 0 {name=l294 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1400 0 0 {name=P2BN
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1370 0 0 {name=l295 lab=p2}
C {devices/lab_pin.sym} 620 1400 0 0 {name=l296 lab=p2a}
C {devices/lab_pin.sym} 660 1430 0 0 {name=l297 lab=vss}
C {devices/lab_pin.sym} 660 1400 0 0 {name=l298 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1400 0 0 {name=P3AP
model=sg13_lv_pmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1430 0 0 {name=l299 lab=p3a}
C {devices/lab_pin.sym} 780 1400 0 0 {name=l300 lab=r3q}
C {devices/lab_pin.sym} 820 1370 0 0 {name=l301 lab=vdd}
C {devices/lab_pin.sym} 820 1400 0 0 {name=l302 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 1400 0 0 {name=P3AN
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1370 0 0 {name=l303 lab=p3a}
C {devices/lab_pin.sym} 940 1400 0 0 {name=l304 lab=r3q}
C {devices/lab_pin.sym} 980 1430 0 0 {name=l305 lab=vss}
C {devices/lab_pin.sym} 980 1400 0 0 {name=l306 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1400 0 0 {name=P3BP
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1430 0 0 {name=l307 lab=p3}
C {devices/lab_pin.sym} 1100 1400 0 0 {name=l308 lab=p3a}
C {devices/lab_pin.sym} 1140 1370 0 0 {name=l309 lab=vdd}
C {devices/lab_pin.sym} 1140 1400 0 0 {name=l310 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 1400 0 0 {name=P3BN
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1370 0 0 {name=l311 lab=p3}
C {devices/lab_pin.sym} 1260 1400 0 0 {name=l312 lab=p3a}
C {devices/lab_pin.sym} 1300 1430 0 0 {name=l313 lab=vss}
C {devices/lab_pin.sym} 1300 1400 0 0 {name=l314 lab=vss}
