v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} -300 -400 0 0 {name=pin0 lab=vdd}
C {devices/iopin.sym} -300 -360 0 0 {name=pin1 lab=vss}
C {devices/opin.sym} -300 -320 0 0 {name=pin2 lab=ptat}
C {devices/opin.sym} -300 -280 0 0 {name=pin3 lab=ctat}
C {devices/ipin.sym} -300 -240 0 0 {name=pin4 lab=chop}
C {devices/ipin.sym} -300 -200 0 0 {name=pin5 lab=p1}
C {devices/ipin.sym} -300 -160 0 0 {name=pin6 lab=p2}
C {devices/ipin.sym} -300 -120 0 0 {name=pin7 lab=p3}
C {devices/ipin.sym} -300 -80 0 0 {name=pin8 lab=nbias}
T {Core: mirrors M1-M3, DEM switches, pnpMPA pair (1x / 8x), R1, PTAT gain R2 and filter CF} 0 -480 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 -380 0 0 {name=M1
model=sg13_lv_pmos
w=20u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 -350 0 0 {name=l1 lab=md1}
C {devices/lab_pin.sym} -20 -380 0 0 {name=l2 lab=vg}
C {devices/lab_pin.sym} 20 -410 0 0 {name=l3 lab=vdd}
C {devices/lab_pin.sym} 20 -380 0 0 {name=l4 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 -380 0 0 {name=M2
model=sg13_lv_pmos
w=20u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 -350 0 0 {name=l5 lab=md2}
C {devices/lab_pin.sym} 140 -380 0 0 {name=l6 lab=vg}
C {devices/lab_pin.sym} 180 -410 0 0 {name=l7 lab=vdd}
C {devices/lab_pin.sym} 180 -380 0 0 {name=l8 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 -380 0 0 {name=M3
model=sg13_lv_pmos
w=20u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 -350 0 0 {name=l9 lab=md3}
C {devices/lab_pin.sym} 300 -380 0 0 {name=l10 lab=vg}
C {devices/lab_pin.sym} 340 -410 0 0 {name=l11 lab=vdd}
C {devices/lab_pin.sym} 340 -380 0 0 {name=l12 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 -240 0 0 {name=MND11
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 -270 0 0 {name=l13 lab=md1}
C {devices/lab_pin.sym} -20 -240 0 0 {name=l14 lab=p1}
C {devices/lab_pin.sym} 20 -210 0 0 {name=l15 lab=sa}
C {devices/lab_pin.sym} 20 -240 0 0 {name=l16 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 -240 0 0 {name=MPD11
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 -210 0 0 {name=l17 lab=md1}
C {devices/lab_pin.sym} 140 -240 0 0 {name=l18 lab=p1b}
C {devices/lab_pin.sym} 180 -270 0 0 {name=l19 lab=sa}
C {devices/lab_pin.sym} 180 -240 0 0 {name=l20 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 -240 0 0 {name=MND12
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 -270 0 0 {name=l21 lab=md2}
C {devices/lab_pin.sym} 300 -240 0 0 {name=l22 lab=p1}
C {devices/lab_pin.sym} 340 -210 0 0 {name=l23 lab=sb}
C {devices/lab_pin.sym} 340 -240 0 0 {name=l24 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 -240 0 0 {name=MPD12
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 -210 0 0 {name=l25 lab=md2}
C {devices/lab_pin.sym} 460 -240 0 0 {name=l26 lab=p1b}
C {devices/lab_pin.sym} 500 -270 0 0 {name=l27 lab=sb}
C {devices/lab_pin.sym} 500 -240 0 0 {name=l28 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 -240 0 0 {name=MND13
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 -270 0 0 {name=l29 lab=md3}
C {devices/lab_pin.sym} 620 -240 0 0 {name=l30 lab=p1}
C {devices/lab_pin.sym} 660 -210 0 0 {name=l31 lab=sp}
C {devices/lab_pin.sym} 660 -240 0 0 {name=l32 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 -240 0 0 {name=MPD13
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 -210 0 0 {name=l33 lab=md3}
C {devices/lab_pin.sym} 780 -240 0 0 {name=l34 lab=p1b}
C {devices/lab_pin.sym} 820 -270 0 0 {name=l35 lab=sp}
C {devices/lab_pin.sym} 820 -240 0 0 {name=l36 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 -100 0 0 {name=MND21
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 -130 0 0 {name=l37 lab=md1}
C {devices/lab_pin.sym} -20 -100 0 0 {name=l38 lab=p2}
C {devices/lab_pin.sym} 20 -70 0 0 {name=l39 lab=sb}
C {devices/lab_pin.sym} 20 -100 0 0 {name=l40 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 -100 0 0 {name=MPD21
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 -70 0 0 {name=l41 lab=md1}
C {devices/lab_pin.sym} 140 -100 0 0 {name=l42 lab=p2b}
C {devices/lab_pin.sym} 180 -130 0 0 {name=l43 lab=sb}
C {devices/lab_pin.sym} 180 -100 0 0 {name=l44 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 -100 0 0 {name=MND22
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 -130 0 0 {name=l45 lab=md2}
C {devices/lab_pin.sym} 300 -100 0 0 {name=l46 lab=p2}
C {devices/lab_pin.sym} 340 -70 0 0 {name=l47 lab=sp}
C {devices/lab_pin.sym} 340 -100 0 0 {name=l48 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 -100 0 0 {name=MPD22
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 -70 0 0 {name=l49 lab=md2}
C {devices/lab_pin.sym} 460 -100 0 0 {name=l50 lab=p2b}
C {devices/lab_pin.sym} 500 -130 0 0 {name=l51 lab=sp}
C {devices/lab_pin.sym} 500 -100 0 0 {name=l52 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 -100 0 0 {name=MND23
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 -130 0 0 {name=l53 lab=md3}
C {devices/lab_pin.sym} 620 -100 0 0 {name=l54 lab=p2}
C {devices/lab_pin.sym} 660 -70 0 0 {name=l55 lab=sa}
C {devices/lab_pin.sym} 660 -100 0 0 {name=l56 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 -100 0 0 {name=MPD23
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 -70 0 0 {name=l57 lab=md3}
C {devices/lab_pin.sym} 780 -100 0 0 {name=l58 lab=p2b}
C {devices/lab_pin.sym} 820 -130 0 0 {name=l59 lab=sa}
C {devices/lab_pin.sym} 820 -100 0 0 {name=l60 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 40 0 0 {name=MND31
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 10 0 0 {name=l61 lab=md1}
C {devices/lab_pin.sym} -20 40 0 0 {name=l62 lab=p3}
C {devices/lab_pin.sym} 20 70 0 0 {name=l63 lab=sp}
C {devices/lab_pin.sym} 20 40 0 0 {name=l64 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 40 0 0 {name=MPD31
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 70 0 0 {name=l65 lab=md1}
C {devices/lab_pin.sym} 140 40 0 0 {name=l66 lab=p3b}
C {devices/lab_pin.sym} 180 10 0 0 {name=l67 lab=sp}
C {devices/lab_pin.sym} 180 40 0 0 {name=l68 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 40 0 0 {name=MND32
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 10 0 0 {name=l69 lab=md2}
C {devices/lab_pin.sym} 300 40 0 0 {name=l70 lab=p3}
C {devices/lab_pin.sym} 340 70 0 0 {name=l71 lab=sa}
C {devices/lab_pin.sym} 340 40 0 0 {name=l72 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 40 0 0 {name=MPD32
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 70 0 0 {name=l73 lab=md2}
C {devices/lab_pin.sym} 460 40 0 0 {name=l74 lab=p3b}
C {devices/lab_pin.sym} 500 10 0 0 {name=l75 lab=sa}
C {devices/lab_pin.sym} 500 40 0 0 {name=l76 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 40 0 0 {name=MND33
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 10 0 0 {name=l77 lab=md3}
C {devices/lab_pin.sym} 620 40 0 0 {name=l78 lab=p3}
C {devices/lab_pin.sym} 660 70 0 0 {name=l79 lab=sb}
C {devices/lab_pin.sym} 660 40 0 0 {name=l80 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 40 0 0 {name=MPD33
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 70 0 0 {name=l81 lab=md3}
C {devices/lab_pin.sym} 780 40 0 0 {name=l82 lab=p3b}
C {devices/lab_pin.sym} 820 10 0 0 {name=l83 lab=sb}
C {devices/lab_pin.sym} 820 40 0 0 {name=l84 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 -380 0 0 {name=MC1
model=sg13_lv_pmos
w=20u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 -350 0 0 {name=l85 lab=a}
C {devices/lab_pin.sym} 460 -380 0 0 {name=l86 lab=vc}
C {devices/lab_pin.sym} 500 -410 0 0 {name=l87 lab=sa}
C {devices/lab_pin.sym} 500 -380 0 0 {name=l88 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 -380 0 0 {name=MC2
model=sg13_lv_pmos
w=20u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 -350 0 0 {name=l89 lab=b}
C {devices/lab_pin.sym} 620 -380 0 0 {name=l90 lab=vc}
C {devices/lab_pin.sym} 660 -410 0 0 {name=l91 lab=sb}
C {devices/lab_pin.sym} 660 -380 0 0 {name=l92 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 -380 0 0 {name=MC3
model=sg13_lv_pmos
w=20u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 -350 0 0 {name=l93 lab=pt}
C {devices/lab_pin.sym} 780 -380 0 0 {name=l94 lab=vc}
C {devices/lab_pin.sym} 820 -410 0 0 {name=l95 lab=sp}
C {devices/lab_pin.sym} 820 -380 0 0 {name=l96 lab=vdd}
T {Cascode bias: MCS takes a quarter of nbias through RC, so vc = vdd - I*RC - |Vgs(MCB)| and every mirror drain sits at about vdd - 0.12 V} 0 2860 0 0 0.4 0.4 {}
C {sg13g2_pr/rppd.sym} 0 2960 0 0 {name=RC
model=rppd
w=0.5e-6
l=1530u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 0 2930 0 0 {name=l97 lab=vdd}
C {devices/lab_pin.sym} 0 2990 0 0 {name=l98 lab=cs}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 2960 0 0 {name=MCB
model=sg13_lv_pmos
w=20u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 2990 0 0 {name=l99 lab=vc}
C {devices/lab_pin.sym} 140 2960 0 0 {name=l100 lab=vc}
C {devices/lab_pin.sym} 180 2930 0 0 {name=l101 lab=cs}
C {devices/lab_pin.sym} 180 2960 0 0 {name=l102 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 2960 0 0 {name=MCS
model=sg13_lv_nmos
w=1u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 2930 0 0 {name=l103 lab=vc}
C {devices/lab_pin.sym} 300 2960 0 0 {name=l104 lab=nbias}
C {devices/lab_pin.sym} 340 2990 0 0 {name=l105 lab=vss}
C {devices/lab_pin.sym} 340 2960 0 0 {name=l106 lab=vss}
C {sg13g2_pr/pnpMPA.sym} 1100 -240 0 0 {name=Q1
model=pnpMPA
w=1.0e-6
l=2.0e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1120 -210 0 0 {name=l107 lab=vss}
C {devices/lab_pin.sym} 1080 -240 0 0 {name=l108 lab=vss}
C {devices/lab_pin.sym} 1120 -270 0 0 {name=l109 lab=a}
C {sg13g2_pr/rppd.sym} 1260 -360 0 0 {name=R1
model=rppd
w=0.5e-6
l=210u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1260 -390 0 0 {name=l110 lab=b}
C {devices/lab_pin.sym} 1260 -330 0 0 {name=l111 lab=e2}
C {sg13g2_pr/pnpMPA.sym} 1260 -240 0 0 {name=Q2
model=pnpMPA
w=1.0e-6
l=2.0e-6
m=8
spiceprefix=X}
C {devices/lab_pin.sym} 1280 -210 0 0 {name=l112 lab=vss}
C {devices/lab_pin.sym} 1240 -240 0 0 {name=l113 lab=vss}
C {devices/lab_pin.sym} 1280 -270 0 0 {name=l114 lab=e2}
C {sg13g2_pr/rppd.sym} 1420 -240 0 0 {name=R2
model=rppd
w=0.5e-6
l=2310u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1420 -270 0 0 {name=l115 lab=pt}
C {devices/lab_pin.sym} 1420 -210 0 0 {name=l116 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 1540 -240 0 0 {name=CF
model=cap_cmim
w=50e-6
l=50e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1540 -270 0 0 {name=l117 lab=pt}
C {devices/lab_pin.sym} 1540 -210 0 0 {name=l118 lab=vss}
T {Clock inverters (ideal rail-referenced clocks drive chop, p1, p2, p3)} 0 280 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 360 0 0 {name=MIP0
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 390 0 0 {name=l119 lab=chopb}
C {devices/lab_pin.sym} -20 360 0 0 {name=l120 lab=chop}
C {devices/lab_pin.sym} 20 330 0 0 {name=l121 lab=vdd}
C {devices/lab_pin.sym} 20 360 0 0 {name=l122 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 500 0 0 {name=MIN0
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 470 0 0 {name=l123 lab=chopb}
C {devices/lab_pin.sym} -20 500 0 0 {name=l124 lab=chop}
C {devices/lab_pin.sym} 20 530 0 0 {name=l125 lab=vss}
C {devices/lab_pin.sym} 20 500 0 0 {name=l126 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 360 0 0 {name=MIP1
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 390 0 0 {name=l127 lab=p1b}
C {devices/lab_pin.sym} 140 360 0 0 {name=l128 lab=p1}
C {devices/lab_pin.sym} 180 330 0 0 {name=l129 lab=vdd}
C {devices/lab_pin.sym} 180 360 0 0 {name=l130 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 160 500 0 0 {name=MIN1
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 470 0 0 {name=l131 lab=p1b}
C {devices/lab_pin.sym} 140 500 0 0 {name=l132 lab=p1}
C {devices/lab_pin.sym} 180 530 0 0 {name=l133 lab=vss}
C {devices/lab_pin.sym} 180 500 0 0 {name=l134 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 360 0 0 {name=MIP2
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 390 0 0 {name=l135 lab=p2b}
C {devices/lab_pin.sym} 300 360 0 0 {name=l136 lab=p2}
C {devices/lab_pin.sym} 340 330 0 0 {name=l137 lab=vdd}
C {devices/lab_pin.sym} 340 360 0 0 {name=l138 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 500 0 0 {name=MIN2
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 470 0 0 {name=l139 lab=p2b}
C {devices/lab_pin.sym} 300 500 0 0 {name=l140 lab=p2}
C {devices/lab_pin.sym} 340 530 0 0 {name=l141 lab=vss}
C {devices/lab_pin.sym} 340 500 0 0 {name=l142 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 360 0 0 {name=MIP3
model=sg13_lv_pmos
w=2u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 390 0 0 {name=l143 lab=p3b}
C {devices/lab_pin.sym} 460 360 0 0 {name=l144 lab=p3}
C {devices/lab_pin.sym} 500 330 0 0 {name=l145 lab=vdd}
C {devices/lab_pin.sym} 500 360 0 0 {name=l146 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 500 0 0 {name=MIN3
model=sg13_lv_nmos
w=1u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 470 0 0 {name=l147 lab=p3b}
C {devices/lab_pin.sym} 460 500 0 0 {name=l148 lab=p3}
C {devices/lab_pin.sym} 500 530 0 0 {name=l149 lab=vss}
C {devices/lab_pin.sym} 500 500 0 0 {name=l150 lab=vss}
T {Core amplifier, chopped as a whole (input, load-diode and output selectors); CC holds vg to vdd} 0 620 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 700 0 0 {name=AMP1
model=sg13_lv_pmos
w=10u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 730 0 0 {name=l151 lab=Ad1}
C {devices/lab_pin.sym} -20 700 0 0 {name=l152 lab=Alg}
C {devices/lab_pin.sym} 20 670 0 0 {name=l153 lab=vdd}
C {devices/lab_pin.sym} 20 700 0 0 {name=l154 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 700 0 0 {name=AMP2
model=sg13_lv_pmos
w=10u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 730 0 0 {name=l155 lab=Ad2}
C {devices/lab_pin.sym} 140 700 0 0 {name=l156 lab=Alg}
C {devices/lab_pin.sym} 180 670 0 0 {name=l157 lab=vdd}
C {devices/lab_pin.sym} 180 700 0 0 {name=l158 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 700 0 0 {name=AMN1
model=sg13_lv_nmos
w=16u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 670 0 0 {name=l159 lab=Ad1}
C {devices/lab_pin.sym} 300 700 0 0 {name=l160 lab=Ag1}
C {devices/lab_pin.sym} 340 730 0 0 {name=l161 lab=Atail}
C {devices/lab_pin.sym} 340 700 0 0 {name=l162 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 700 0 0 {name=AMN2
model=sg13_lv_nmos
w=16u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 670 0 0 {name=l163 lab=Ad2}
C {devices/lab_pin.sym} 460 700 0 0 {name=l164 lab=Ag2}
C {devices/lab_pin.sym} 500 730 0 0 {name=l165 lab=Atail}
C {devices/lab_pin.sym} 500 700 0 0 {name=l166 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 700 0 0 {name=AMT
model=sg13_lv_nmos
w=4u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 670 0 0 {name=l167 lab=Atail}
C {devices/lab_pin.sym} 620 700 0 0 {name=l168 lab=nbias_c}
C {devices/lab_pin.sym} 660 730 0 0 {name=l169 lab=vss}
C {devices/lab_pin.sym} 660 700 0 0 {name=l170 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 980 0 0 {name=MNAI1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 950 0 0 {name=l171 lab=a}
C {devices/lab_pin.sym} -20 980 0 0 {name=l172 lab=chopb}
C {devices/lab_pin.sym} 20 1010 0 0 {name=l173 lab=Ag1}
C {devices/lab_pin.sym} 20 980 0 0 {name=l174 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 980 0 0 {name=MPAI1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1010 0 0 {name=l175 lab=a}
C {devices/lab_pin.sym} 140 980 0 0 {name=l176 lab=chop}
C {devices/lab_pin.sym} 180 950 0 0 {name=l177 lab=Ag1}
C {devices/lab_pin.sym} 180 980 0 0 {name=l178 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 980 0 0 {name=MNAI2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 950 0 0 {name=l179 lab=b}
C {devices/lab_pin.sym} 300 980 0 0 {name=l180 lab=chopb}
C {devices/lab_pin.sym} 340 1010 0 0 {name=l181 lab=Ag2}
C {devices/lab_pin.sym} 340 980 0 0 {name=l182 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 980 0 0 {name=MPAI2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1010 0 0 {name=l183 lab=b}
C {devices/lab_pin.sym} 460 980 0 0 {name=l184 lab=chop}
C {devices/lab_pin.sym} 500 950 0 0 {name=l185 lab=Ag2}
C {devices/lab_pin.sym} 500 980 0 0 {name=l186 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 980 0 0 {name=MNAI3
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 950 0 0 {name=l187 lab=b}
C {devices/lab_pin.sym} 620 980 0 0 {name=l188 lab=chop}
C {devices/lab_pin.sym} 660 1010 0 0 {name=l189 lab=Ag1}
C {devices/lab_pin.sym} 660 980 0 0 {name=l190 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 980 0 0 {name=MPAI3
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1010 0 0 {name=l191 lab=b}
C {devices/lab_pin.sym} 780 980 0 0 {name=l192 lab=chopb}
C {devices/lab_pin.sym} 820 950 0 0 {name=l193 lab=Ag1}
C {devices/lab_pin.sym} 820 980 0 0 {name=l194 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 980 0 0 {name=MNAI4
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 950 0 0 {name=l195 lab=a}
C {devices/lab_pin.sym} 940 980 0 0 {name=l196 lab=chop}
C {devices/lab_pin.sym} 980 1010 0 0 {name=l197 lab=Ag2}
C {devices/lab_pin.sym} 980 980 0 0 {name=l198 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 980 0 0 {name=MPAI4
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1010 0 0 {name=l199 lab=a}
C {devices/lab_pin.sym} 1100 980 0 0 {name=l200 lab=chopb}
C {devices/lab_pin.sym} 1140 950 0 0 {name=l201 lab=Ag2}
C {devices/lab_pin.sym} 1140 980 0 0 {name=l202 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 1120 0 0 {name=MNAL1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1090 0 0 {name=l203 lab=Ad2}
C {devices/lab_pin.sym} -20 1120 0 0 {name=l204 lab=chopb}
C {devices/lab_pin.sym} 20 1150 0 0 {name=l205 lab=Alg}
C {devices/lab_pin.sym} 20 1120 0 0 {name=l206 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1120 0 0 {name=MPAL1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1150 0 0 {name=l207 lab=Ad2}
C {devices/lab_pin.sym} 140 1120 0 0 {name=l208 lab=chop}
C {devices/lab_pin.sym} 180 1090 0 0 {name=l209 lab=Alg}
C {devices/lab_pin.sym} 180 1120 0 0 {name=l210 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1120 0 0 {name=MNAL2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1090 0 0 {name=l211 lab=Ad1}
C {devices/lab_pin.sym} 300 1120 0 0 {name=l212 lab=chop}
C {devices/lab_pin.sym} 340 1150 0 0 {name=l213 lab=Alg}
C {devices/lab_pin.sym} 340 1120 0 0 {name=l214 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 1120 0 0 {name=MPAL2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1150 0 0 {name=l215 lab=Ad1}
C {devices/lab_pin.sym} 460 1120 0 0 {name=l216 lab=chopb}
C {devices/lab_pin.sym} 500 1090 0 0 {name=l217 lab=Alg}
C {devices/lab_pin.sym} 500 1120 0 0 {name=l218 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1120 0 0 {name=MNAO1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1090 0 0 {name=l219 lab=Ad1}
C {devices/lab_pin.sym} 620 1120 0 0 {name=l220 lab=chopb}
C {devices/lab_pin.sym} 660 1150 0 0 {name=l221 lab=vg}
C {devices/lab_pin.sym} 660 1120 0 0 {name=l222 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1120 0 0 {name=MPAO1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1150 0 0 {name=l223 lab=Ad1}
C {devices/lab_pin.sym} 780 1120 0 0 {name=l224 lab=chop}
C {devices/lab_pin.sym} 820 1090 0 0 {name=l225 lab=vg}
C {devices/lab_pin.sym} 820 1120 0 0 {name=l226 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 1120 0 0 {name=MNAO2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1090 0 0 {name=l227 lab=Ad2}
C {devices/lab_pin.sym} 940 1120 0 0 {name=l228 lab=chop}
C {devices/lab_pin.sym} 980 1150 0 0 {name=l229 lab=vg}
C {devices/lab_pin.sym} 980 1120 0 0 {name=l230 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1120 0 0 {name=MPAO2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1150 0 0 {name=l231 lab=Ad2}
C {devices/lab_pin.sym} 1100 1120 0 0 {name=l232 lab=chopb}
C {devices/lab_pin.sym} 1140 1090 0 0 {name=l233 lab=vg}
C {devices/lab_pin.sym} 1140 1120 0 0 {name=l234 lab=vdd}
C {sg13g2_pr/cap_cmim.sym} 1000 700 0 0 {name=CC
model=cap_cmim
w=58e-6
l=58e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1000 670 0 0 {name=l235 lab=vdd}
C {devices/lab_pin.sym} 1000 730 0 0 {name=l236 lab=vg}
T {PTAT buffer: chopped first stage, PMOS output stage, Miller RZ-CM} 0 1300 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 1380 0 0 {name=BMP1
model=sg13_lv_pmos
w=2.5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1410 0 0 {name=l237 lab=Bd1}
C {devices/lab_pin.sym} -20 1380 0 0 {name=l238 lab=Blg}
C {devices/lab_pin.sym} 20 1350 0 0 {name=l239 lab=vdd}
C {devices/lab_pin.sym} 20 1380 0 0 {name=l240 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1380 0 0 {name=BMP2
model=sg13_lv_pmos
w=2.5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1410 0 0 {name=l241 lab=Bd2}
C {devices/lab_pin.sym} 140 1380 0 0 {name=l242 lab=Blg}
C {devices/lab_pin.sym} 180 1350 0 0 {name=l243 lab=vdd}
C {devices/lab_pin.sym} 180 1380 0 0 {name=l244 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1380 0 0 {name=BMN1
model=sg13_lv_nmos
w=4u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1350 0 0 {name=l245 lab=Bd1}
C {devices/lab_pin.sym} 300 1380 0 0 {name=l246 lab=Bg1}
C {devices/lab_pin.sym} 340 1410 0 0 {name=l247 lab=Btail}
C {devices/lab_pin.sym} 340 1380 0 0 {name=l248 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1380 0 0 {name=BMN2
model=sg13_lv_nmos
w=4u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1350 0 0 {name=l249 lab=Bd2}
C {devices/lab_pin.sym} 460 1380 0 0 {name=l250 lab=Bg2}
C {devices/lab_pin.sym} 500 1410 0 0 {name=l251 lab=Btail}
C {devices/lab_pin.sym} 500 1380 0 0 {name=l252 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1380 0 0 {name=BMT
model=sg13_lv_nmos
w=1u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1350 0 0 {name=l253 lab=Btail}
C {devices/lab_pin.sym} 620 1380 0 0 {name=l254 lab=nbias}
C {devices/lab_pin.sym} 660 1410 0 0 {name=l255 lab=vss}
C {devices/lab_pin.sym} 660 1380 0 0 {name=l256 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 1660 0 0 {name=MNBI1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1630 0 0 {name=l257 lab=pt}
C {devices/lab_pin.sym} -20 1660 0 0 {name=l258 lab=chopb}
C {devices/lab_pin.sym} 20 1690 0 0 {name=l259 lab=Bg1}
C {devices/lab_pin.sym} 20 1660 0 0 {name=l260 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1660 0 0 {name=MPBI1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1690 0 0 {name=l261 lab=pt}
C {devices/lab_pin.sym} 140 1660 0 0 {name=l262 lab=chop}
C {devices/lab_pin.sym} 180 1630 0 0 {name=l263 lab=Bg1}
C {devices/lab_pin.sym} 180 1660 0 0 {name=l264 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1660 0 0 {name=MNBI2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1630 0 0 {name=l265 lab=ptat}
C {devices/lab_pin.sym} 300 1660 0 0 {name=l266 lab=chopb}
C {devices/lab_pin.sym} 340 1690 0 0 {name=l267 lab=Bg2}
C {devices/lab_pin.sym} 340 1660 0 0 {name=l268 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 1660 0 0 {name=MPBI2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1690 0 0 {name=l269 lab=ptat}
C {devices/lab_pin.sym} 460 1660 0 0 {name=l270 lab=chop}
C {devices/lab_pin.sym} 500 1630 0 0 {name=l271 lab=Bg2}
C {devices/lab_pin.sym} 500 1660 0 0 {name=l272 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1660 0 0 {name=MNBI3
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1630 0 0 {name=l273 lab=ptat}
C {devices/lab_pin.sym} 620 1660 0 0 {name=l274 lab=chop}
C {devices/lab_pin.sym} 660 1690 0 0 {name=l275 lab=Bg1}
C {devices/lab_pin.sym} 660 1660 0 0 {name=l276 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1660 0 0 {name=MPBI3
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1690 0 0 {name=l277 lab=ptat}
C {devices/lab_pin.sym} 780 1660 0 0 {name=l278 lab=chopb}
C {devices/lab_pin.sym} 820 1630 0 0 {name=l279 lab=Bg1}
C {devices/lab_pin.sym} 820 1660 0 0 {name=l280 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 1660 0 0 {name=MNBI4
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1630 0 0 {name=l281 lab=pt}
C {devices/lab_pin.sym} 940 1660 0 0 {name=l282 lab=chop}
C {devices/lab_pin.sym} 980 1690 0 0 {name=l283 lab=Bg2}
C {devices/lab_pin.sym} 980 1660 0 0 {name=l284 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1660 0 0 {name=MPBI4
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1690 0 0 {name=l285 lab=pt}
C {devices/lab_pin.sym} 1100 1660 0 0 {name=l286 lab=chopb}
C {devices/lab_pin.sym} 1140 1630 0 0 {name=l287 lab=Bg2}
C {devices/lab_pin.sym} 1140 1660 0 0 {name=l288 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 1800 0 0 {name=MNBL1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 1770 0 0 {name=l289 lab=Bd2}
C {devices/lab_pin.sym} -20 1800 0 0 {name=l290 lab=chopb}
C {devices/lab_pin.sym} 20 1830 0 0 {name=l291 lab=Blg}
C {devices/lab_pin.sym} 20 1800 0 0 {name=l292 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1800 0 0 {name=MPBL1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 1830 0 0 {name=l293 lab=Bd2}
C {devices/lab_pin.sym} 140 1800 0 0 {name=l294 lab=chop}
C {devices/lab_pin.sym} 180 1770 0 0 {name=l295 lab=Blg}
C {devices/lab_pin.sym} 180 1800 0 0 {name=l296 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1800 0 0 {name=MNBL2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1770 0 0 {name=l297 lab=Bd1}
C {devices/lab_pin.sym} 300 1800 0 0 {name=l298 lab=chop}
C {devices/lab_pin.sym} 340 1830 0 0 {name=l299 lab=Blg}
C {devices/lab_pin.sym} 340 1800 0 0 {name=l300 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 1800 0 0 {name=MPBL2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1830 0 0 {name=l301 lab=Bd1}
C {devices/lab_pin.sym} 460 1800 0 0 {name=l302 lab=chopb}
C {devices/lab_pin.sym} 500 1770 0 0 {name=l303 lab=Blg}
C {devices/lab_pin.sym} 500 1800 0 0 {name=l304 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1800 0 0 {name=MNBO1
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1770 0 0 {name=l305 lab=Bd1}
C {devices/lab_pin.sym} 620 1800 0 0 {name=l306 lab=chopb}
C {devices/lab_pin.sym} 660 1830 0 0 {name=l307 lab=bo}
C {devices/lab_pin.sym} 660 1800 0 0 {name=l308 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1800 0 0 {name=MPBO1
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1830 0 0 {name=l309 lab=Bd1}
C {devices/lab_pin.sym} 780 1800 0 0 {name=l310 lab=chop}
C {devices/lab_pin.sym} 820 1770 0 0 {name=l311 lab=bo}
C {devices/lab_pin.sym} 820 1800 0 0 {name=l312 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 1800 0 0 {name=MNBO2
model=sg13_lv_nmos
w=2u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1770 0 0 {name=l313 lab=Bd2}
C {devices/lab_pin.sym} 940 1800 0 0 {name=l314 lab=chop}
C {devices/lab_pin.sym} 980 1830 0 0 {name=l315 lab=bo}
C {devices/lab_pin.sym} 980 1800 0 0 {name=l316 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1800 0 0 {name=MPBO2
model=sg13_lv_pmos
w=4u
l=0.3u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1830 0 0 {name=l317 lab=Bd2}
C {devices/lab_pin.sym} 1100 1800 0 0 {name=l318 lab=chopb}
C {devices/lab_pin.sym} 1140 1770 0 0 {name=l319 lab=bo}
C {devices/lab_pin.sym} 1140 1800 0 0 {name=l320 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 900 1380 0 0 {name=BMPO
model=sg13_lv_pmos
w=20u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 920 1410 0 0 {name=l321 lab=ptat}
C {devices/lab_pin.sym} 880 1380 0 0 {name=l322 lab=bo}
C {devices/lab_pin.sym} 920 1350 0 0 {name=l323 lab=vdd}
C {devices/lab_pin.sym} 920 1380 0 0 {name=l324 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1060 1380 0 0 {name=BMNO
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1080 1350 0 0 {name=l325 lab=ptat}
C {devices/lab_pin.sym} 1040 1380 0 0 {name=l326 lab=nbias}
C {devices/lab_pin.sym} 1080 1410 0 0 {name=l327 lab=vss}
C {devices/lab_pin.sym} 1080 1380 0 0 {name=l328 lab=vss}
C {sg13g2_pr/rppd.sym} 1200 1380 0 0 {name=BRZ
model=rppd
w=0.5e-6
l=100u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1200 1350 0 0 {name=l329 lab=bo}
C {devices/lab_pin.sym} 1200 1410 0 0 {name=l330 lab=bz}
C {sg13g2_pr/cap_cmim.sym} 1320 1380 0 0 {name=BCM
model=cap_cmim
w=58e-6
l=58e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1320 1350 0 0 {name=l331 lab=bz}
C {devices/lab_pin.sym} 1320 1410 0 0 {name=l332 lab=ptat}
T {CTAT buffer (static): buffers the Q1 emitter voltage} 0 1900 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 0 1980 0 0 {name=CMP1
model=sg13_lv_pmos
w=5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 2010 0 0 {name=l333 lab=co}
C {devices/lab_pin.sym} -20 1980 0 0 {name=l334 lab=Cd2}
C {devices/lab_pin.sym} 20 1950 0 0 {name=l335 lab=vdd}
C {devices/lab_pin.sym} 20 1980 0 0 {name=l336 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 160 1980 0 0 {name=CMP2
model=sg13_lv_pmos
w=5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 180 2010 0 0 {name=l337 lab=Cd2}
C {devices/lab_pin.sym} 140 1980 0 0 {name=l338 lab=Cd2}
C {devices/lab_pin.sym} 180 1950 0 0 {name=l339 lab=vdd}
C {devices/lab_pin.sym} 180 1980 0 0 {name=l340 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1980 0 0 {name=CMN1
model=sg13_lv_nmos
w=16u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1950 0 0 {name=l341 lab=co}
C {devices/lab_pin.sym} 300 1980 0 0 {name=l342 lab=a}
C {devices/lab_pin.sym} 340 2010 0 0 {name=l343 lab=Ctail}
C {devices/lab_pin.sym} 340 1980 0 0 {name=l344 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1980 0 0 {name=CMN2
model=sg13_lv_nmos
w=16u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1950 0 0 {name=l345 lab=Cd2}
C {devices/lab_pin.sym} 460 1980 0 0 {name=l346 lab=ctat}
C {devices/lab_pin.sym} 500 2010 0 0 {name=l347 lab=Ctail}
C {devices/lab_pin.sym} 500 1980 0 0 {name=l348 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 1980 0 0 {name=CMT
model=sg13_lv_nmos
w=1u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1950 0 0 {name=l349 lab=Ctail}
C {devices/lab_pin.sym} 620 1980 0 0 {name=l350 lab=nbias}
C {devices/lab_pin.sym} 660 2010 0 0 {name=l351 lab=vss}
C {devices/lab_pin.sym} 660 1980 0 0 {name=l352 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 900 1980 0 0 {name=CMPO
model=sg13_lv_pmos
w=10u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 920 2010 0 0 {name=l353 lab=ctat}
C {devices/lab_pin.sym} 880 1980 0 0 {name=l354 lab=co}
C {devices/lab_pin.sym} 920 1950 0 0 {name=l355 lab=vdd}
C {devices/lab_pin.sym} 920 1980 0 0 {name=l356 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1060 1980 0 0 {name=CMNO
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1080 1950 0 0 {name=l357 lab=ctat}
C {devices/lab_pin.sym} 1040 1980 0 0 {name=l358 lab=nbias}
C {devices/lab_pin.sym} 1080 2010 0 0 {name=l359 lab=vss}
C {devices/lab_pin.sym} 1080 1980 0 0 {name=l360 lab=vss}
C {sg13g2_pr/rppd.sym} 1200 1980 0 0 {name=CRZ
model=rppd
w=0.5e-6
l=100u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1200 1950 0 0 {name=l361 lab=co}
C {devices/lab_pin.sym} 1200 2010 0 0 {name=l362 lab=cz}
C {sg13g2_pr/cap_cmim.sym} 1320 1980 0 0 {name=CCM
model=cap_cmim
w=58e-6
l=58e-6
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1320 1950 0 0 {name=l363 lab=cz}
C {devices/lab_pin.sym} 1320 2010 0 0 {name=l364 lab=ctat}
T {Startup: MSP copies half the mirror current into a 36-device pull-down; MSUSW pulls vg low until it flows. nbias comes from por_vref (issue #85)} 0 2200 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 2300 0 0 {name=MSP
model=sg13_lv_pmos
w=10u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 2330 0 0 {name=l373 lab=su_s}
C {devices/lab_pin.sym} 300 2300 0 0 {name=l374 lab=vg}
C {devices/lab_pin.sym} 340 2270 0 0 {name=l375 lab=vdd}
C {devices/lab_pin.sym} 340 2300 0 0 {name=l376 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 2300 0 0 {name=MSPD1
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2270 0 0 {name=l377 lab=su_s}
C {devices/lab_pin.sym} 460 2300 0 0 {name=l378 lab=vdd}
C {devices/lab_pin.sym} 500 2330 0 0 {name=l379 lab=su_m1}
C {devices/lab_pin.sym} 500 2300 0 0 {name=l380 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 2440 0 0 {name=MSPD2
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2410 0 0 {name=l381 lab=su_m1}
C {devices/lab_pin.sym} 460 2440 0 0 {name=l382 lab=vdd}
C {devices/lab_pin.sym} 500 2470 0 0 {name=l383 lab=su_m2}
C {devices/lab_pin.sym} 500 2440 0 0 {name=l384 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 2580 0 0 {name=MSPD3
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2550 0 0 {name=l385 lab=su_m2}
C {devices/lab_pin.sym} 460 2580 0 0 {name=l386 lab=vdd}
C {devices/lab_pin.sym} 500 2610 0 0 {name=l387 lab=su_m3}
C {devices/lab_pin.sym} 500 2580 0 0 {name=l388 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 2720 0 0 {name=MSPD4
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2690 0 0 {name=l389 lab=su_m3}
C {devices/lab_pin.sym} 460 2720 0 0 {name=l390 lab=vdd}
C {devices/lab_pin.sym} 500 2750 0 0 {name=l391 lab=su_m4}
C {devices/lab_pin.sym} 500 2720 0 0 {name=l392 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 2860 0 0 {name=MSPD5
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2830 0 0 {name=l393 lab=su_m4}
C {devices/lab_pin.sym} 460 2860 0 0 {name=l394 lab=vdd}
C {devices/lab_pin.sym} 500 2890 0 0 {name=l395 lab=su_m5}
C {devices/lab_pin.sym} 500 2860 0 0 {name=l396 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 3000 0 0 {name=MSPD6
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 2970 0 0 {name=l397 lab=su_m5}
C {devices/lab_pin.sym} 460 3000 0 0 {name=l398 lab=vdd}
C {devices/lab_pin.sym} 500 3030 0 0 {name=l399 lab=su_m6}
C {devices/lab_pin.sym} 500 3000 0 0 {name=l400 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 2300 0 0 {name=MSPD7
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2270 0 0 {name=l401 lab=su_m6}
C {devices/lab_pin.sym} 620 2300 0 0 {name=l402 lab=vdd}
C {devices/lab_pin.sym} 660 2330 0 0 {name=l403 lab=su_m7}
C {devices/lab_pin.sym} 660 2300 0 0 {name=l404 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 2440 0 0 {name=MSPD8
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2410 0 0 {name=l405 lab=su_m7}
C {devices/lab_pin.sym} 620 2440 0 0 {name=l406 lab=vdd}
C {devices/lab_pin.sym} 660 2470 0 0 {name=l407 lab=su_m8}
C {devices/lab_pin.sym} 660 2440 0 0 {name=l408 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 2580 0 0 {name=MSPD9
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2550 0 0 {name=l409 lab=su_m8}
C {devices/lab_pin.sym} 620 2580 0 0 {name=l410 lab=vdd}
C {devices/lab_pin.sym} 660 2610 0 0 {name=l411 lab=su_m9}
C {devices/lab_pin.sym} 660 2580 0 0 {name=l412 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 2720 0 0 {name=MSPD10
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2690 0 0 {name=l413 lab=su_m9}
C {devices/lab_pin.sym} 620 2720 0 0 {name=l414 lab=vdd}
C {devices/lab_pin.sym} 660 2750 0 0 {name=l415 lab=su_m10}
C {devices/lab_pin.sym} 660 2720 0 0 {name=l416 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 2860 0 0 {name=MSPD11
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2830 0 0 {name=l417 lab=su_m10}
C {devices/lab_pin.sym} 620 2860 0 0 {name=l418 lab=vdd}
C {devices/lab_pin.sym} 660 2890 0 0 {name=l419 lab=su_m11}
C {devices/lab_pin.sym} 660 2860 0 0 {name=l420 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 3000 0 0 {name=MSPD12
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 2970 0 0 {name=l421 lab=su_m11}
C {devices/lab_pin.sym} 620 3000 0 0 {name=l422 lab=vdd}
C {devices/lab_pin.sym} 660 3030 0 0 {name=l423 lab=su_m12}
C {devices/lab_pin.sym} 660 3000 0 0 {name=l424 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 2300 0 0 {name=MSPD13
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2270 0 0 {name=l425 lab=su_m12}
C {devices/lab_pin.sym} 780 2300 0 0 {name=l426 lab=vdd}
C {devices/lab_pin.sym} 820 2330 0 0 {name=l427 lab=su_m13}
C {devices/lab_pin.sym} 820 2300 0 0 {name=l428 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 2440 0 0 {name=MSPD14
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2410 0 0 {name=l429 lab=su_m13}
C {devices/lab_pin.sym} 780 2440 0 0 {name=l430 lab=vdd}
C {devices/lab_pin.sym} 820 2470 0 0 {name=l431 lab=su_m14}
C {devices/lab_pin.sym} 820 2440 0 0 {name=l432 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 2580 0 0 {name=MSPD15
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2550 0 0 {name=l433 lab=su_m14}
C {devices/lab_pin.sym} 780 2580 0 0 {name=l434 lab=vdd}
C {devices/lab_pin.sym} 820 2610 0 0 {name=l435 lab=su_m15}
C {devices/lab_pin.sym} 820 2580 0 0 {name=l436 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 2720 0 0 {name=MSPD16
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2690 0 0 {name=l437 lab=su_m15}
C {devices/lab_pin.sym} 780 2720 0 0 {name=l438 lab=vdd}
C {devices/lab_pin.sym} 820 2750 0 0 {name=l439 lab=su_m16}
C {devices/lab_pin.sym} 820 2720 0 0 {name=l440 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 2860 0 0 {name=MSPD17
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2830 0 0 {name=l441 lab=su_m16}
C {devices/lab_pin.sym} 780 2860 0 0 {name=l442 lab=vdd}
C {devices/lab_pin.sym} 820 2890 0 0 {name=l443 lab=su_m17}
C {devices/lab_pin.sym} 820 2860 0 0 {name=l444 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 3000 0 0 {name=MSPD18
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 2970 0 0 {name=l445 lab=su_m17}
C {devices/lab_pin.sym} 780 3000 0 0 {name=l446 lab=vdd}
C {devices/lab_pin.sym} 820 3030 0 0 {name=l447 lab=su_m18}
C {devices/lab_pin.sym} 820 3000 0 0 {name=l448 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 2300 0 0 {name=MSPD19
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2270 0 0 {name=l1002 lab=su_m18}
C {devices/lab_pin.sym} 1580 2300 0 0 {name=l1003 lab=vdd}
C {devices/lab_pin.sym} 1620 2330 0 0 {name=l1004 lab=su_m19}
C {devices/lab_pin.sym} 1620 2300 0 0 {name=l1005 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 2440 0 0 {name=MSPD20
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2410 0 0 {name=l1007 lab=su_m19}
C {devices/lab_pin.sym} 1580 2440 0 0 {name=l1008 lab=vdd}
C {devices/lab_pin.sym} 1620 2470 0 0 {name=l1009 lab=su_m20}
C {devices/lab_pin.sym} 1620 2440 0 0 {name=l1010 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 2580 0 0 {name=MSPD21
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2550 0 0 {name=l1012 lab=su_m20}
C {devices/lab_pin.sym} 1580 2580 0 0 {name=l1013 lab=vdd}
C {devices/lab_pin.sym} 1620 2610 0 0 {name=l1014 lab=su_m21}
C {devices/lab_pin.sym} 1620 2580 0 0 {name=l1015 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 2720 0 0 {name=MSPD22
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2690 0 0 {name=l1017 lab=su_m21}
C {devices/lab_pin.sym} 1580 2720 0 0 {name=l1018 lab=vdd}
C {devices/lab_pin.sym} 1620 2750 0 0 {name=l1019 lab=su_m22}
C {devices/lab_pin.sym} 1620 2720 0 0 {name=l1020 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 2860 0 0 {name=MSPD23
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2830 0 0 {name=l1022 lab=su_m22}
C {devices/lab_pin.sym} 1580 2860 0 0 {name=l1023 lab=vdd}
C {devices/lab_pin.sym} 1620 2890 0 0 {name=l1024 lab=su_m23}
C {devices/lab_pin.sym} 1620 2860 0 0 {name=l1025 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3000 0 0 {name=MSPD24
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2970 0 0 {name=l1027 lab=su_m23}
C {devices/lab_pin.sym} 1580 3000 0 0 {name=l1028 lab=vdd}
C {devices/lab_pin.sym} 1620 3030 0 0 {name=l1029 lab=su_m24}
C {devices/lab_pin.sym} 1620 3000 0 0 {name=l1030 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3140 0 0 {name=MSPD25
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3110 0 0 {name=l1032 lab=su_m24}
C {devices/lab_pin.sym} 1580 3140 0 0 {name=l1033 lab=vdd}
C {devices/lab_pin.sym} 1620 3170 0 0 {name=l1034 lab=su_m25}
C {devices/lab_pin.sym} 1620 3140 0 0 {name=l1035 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3280 0 0 {name=MSPD26
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3250 0 0 {name=l1037 lab=su_m25}
C {devices/lab_pin.sym} 1580 3280 0 0 {name=l1038 lab=vdd}
C {devices/lab_pin.sym} 1620 3310 0 0 {name=l1039 lab=su_m26}
C {devices/lab_pin.sym} 1620 3280 0 0 {name=l1040 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3420 0 0 {name=MSPD27
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3390 0 0 {name=l1042 lab=su_m26}
C {devices/lab_pin.sym} 1580 3420 0 0 {name=l1043 lab=vdd}
C {devices/lab_pin.sym} 1620 3450 0 0 {name=l1044 lab=su_m27}
C {devices/lab_pin.sym} 1620 3420 0 0 {name=l1045 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3560 0 0 {name=MSPD28
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3530 0 0 {name=l1047 lab=su_m27}
C {devices/lab_pin.sym} 1580 3560 0 0 {name=l1048 lab=vdd}
C {devices/lab_pin.sym} 1620 3590 0 0 {name=l1049 lab=su_m28}
C {devices/lab_pin.sym} 1620 3560 0 0 {name=l1050 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3700 0 0 {name=MSPD29
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3670 0 0 {name=l1052 lab=su_m28}
C {devices/lab_pin.sym} 1580 3700 0 0 {name=l1053 lab=vdd}
C {devices/lab_pin.sym} 1620 3730 0 0 {name=l1054 lab=su_m29}
C {devices/lab_pin.sym} 1620 3700 0 0 {name=l1055 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3840 0 0 {name=MSPD30
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3810 0 0 {name=l1057 lab=su_m29}
C {devices/lab_pin.sym} 1580 3840 0 0 {name=l1058 lab=vdd}
C {devices/lab_pin.sym} 1620 3870 0 0 {name=l1059 lab=su_m30}
C {devices/lab_pin.sym} 1620 3840 0 0 {name=l1060 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 3980 0 0 {name=MSPD31
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 3950 0 0 {name=l1062 lab=su_m30}
C {devices/lab_pin.sym} 1580 3980 0 0 {name=l1063 lab=vdd}
C {devices/lab_pin.sym} 1620 4010 0 0 {name=l1064 lab=su_m31}
C {devices/lab_pin.sym} 1620 3980 0 0 {name=l1065 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 4120 0 0 {name=MSPD32
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 4090 0 0 {name=l1067 lab=su_m31}
C {devices/lab_pin.sym} 1580 4120 0 0 {name=l1068 lab=vdd}
C {devices/lab_pin.sym} 1620 4150 0 0 {name=l1069 lab=su_m32}
C {devices/lab_pin.sym} 1620 4120 0 0 {name=l1070 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 4260 0 0 {name=MSPD33
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 4230 0 0 {name=l1072 lab=su_m32}
C {devices/lab_pin.sym} 1580 4260 0 0 {name=l1073 lab=vdd}
C {devices/lab_pin.sym} 1620 4290 0 0 {name=l1074 lab=su_m33}
C {devices/lab_pin.sym} 1620 4260 0 0 {name=l1075 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 4400 0 0 {name=MSPD34
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 4370 0 0 {name=l1077 lab=su_m33}
C {devices/lab_pin.sym} 1580 4400 0 0 {name=l1078 lab=vdd}
C {devices/lab_pin.sym} 1620 4430 0 0 {name=l1079 lab=su_m34}
C {devices/lab_pin.sym} 1620 4400 0 0 {name=l1080 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 4540 0 0 {name=MSPD35
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 4510 0 0 {name=l1082 lab=su_m34}
C {devices/lab_pin.sym} 1580 4540 0 0 {name=l1083 lab=vdd}
C {devices/lab_pin.sym} 1620 4570 0 0 {name=l1084 lab=su_m35}
C {devices/lab_pin.sym} 1620 4540 0 0 {name=l1085 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 4680 0 0 {name=MSPD36
model=sg13_lv_nmos
w=0.15u
l=10u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 4650 0 0 {name=l1087 lab=su_m35}
C {devices/lab_pin.sym} 1580 4680 0 0 {name=l1088 lab=vdd}
C {devices/lab_pin.sym} 1620 4710 0 0 {name=l1089 lab=vss}
C {devices/lab_pin.sym} 1620 4680 0 0 {name=l1090 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 2300 0 0 {name=MSIP
model=sg13_lv_pmos
w=1u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 2330 0 0 {name=l449 lab=su_on}
C {devices/lab_pin.sym} 940 2300 0 0 {name=l450 lab=su_s}
C {devices/lab_pin.sym} 980 2270 0 0 {name=l451 lab=vdd}
C {devices/lab_pin.sym} 980 2300 0 0 {name=l452 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 2300 0 0 {name=MSIN
model=sg13_lv_nmos
w=0.5u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 2270 0 0 {name=l453 lab=su_on}
C {devices/lab_pin.sym} 1100 2300 0 0 {name=l454 lab=su_s}
C {devices/lab_pin.sym} 1140 2330 0 0 {name=l455 lab=vss}
C {devices/lab_pin.sym} 1140 2300 0 0 {name=l456 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 2300 0 0 {name=MSUSW
model=sg13_lv_nmos
w=0.5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 2270 0 0 {name=l457 lab=vg}
C {devices/lab_pin.sym} 1260 2300 0 0 {name=l458 lab=su_on}
C {devices/lab_pin.sym} 1300 2330 0 0 {name=l459 lab=su_sw}
C {devices/lab_pin.sym} 1300 2300 0 0 {name=l460 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 2300 0 0 {name=MSUSW2
model=sg13_lv_nmos
w=0.5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 2270 0 0 {name=l461 lab=su_sw}
C {devices/lab_pin.sym} 1420 2300 0 0 {name=l462 lab=su_on}
C {devices/lab_pin.sym} 1460 2330 0 0 {name=l463 lab=vss}
C {devices/lab_pin.sym} 1460 2300 0 0 {name=l464 lab=vss}
T {Core amplifier tail bias: MPC copies mirror current into MND. RLIM bounds the copy at low vg.} 1600 2000 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 2100 0 0 {name=MPC
model=sg13_lv_pmos
w=10u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 2130 0 0 {name=l2000 lab=copy_d}
C {devices/lab_pin.sym} 1580 2100 0 0 {name=l2001 lab=vg}
C {devices/lab_pin.sym} 1620 2070 0 0 {name=l2002 lab=vdd}
C {devices/lab_pin.sym} 1620 2100 0 0 {name=l2003 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 2100 0 0 {name=MND
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 2070 0 0 {name=l2004 lab=nbias_c}
C {devices/lab_pin.sym} 1740 2100 0 0 {name=l2005 lab=nbias_c}
C {devices/lab_pin.sym} 1780 2130 0 0 {name=l2006 lab=vss}
C {devices/lab_pin.sym} 1780 2100 0 0 {name=l2007 lab=vss}
C {sg13g2_pr/rhigh.sym} 1920 2100 0 0 {name=RLIM
model=rhigh
w=0.5e-6
l=300u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1920 2070 0 0 {name=l2008 lab=copy_d}
C {devices/lab_pin.sym} 1920 2130 0 0 {name=l2009 lab=nbias_c}
