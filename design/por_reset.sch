v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} -300 -400 0 0 {name=pin0 lab=vdd}
C {devices/iopin.sym} -300 -360 0 0 {name=pin1 lab=vss}
C {devices/ipin.sym} -300 -320 0 0 {name=pin2 lab=vref}
C {devices/opin.sym} -300 -280 0 0 {name=pin3 lab=rst_n}
T {Reset path: divider RTP/RB with switched RB2 (hysteresis), NMOS-pair comparator NL/NR with PMOS mirror P1/P2, bias NB/NT/RBIAS, second stage CSP/CSN (PMOS copy of P1 on oa over a narrow NMOS also gated by oa), buffer IANB/IAPB with RCHG in the pull-up supply and PBYP across RCHG (on when released), deglitch RF and CF to VSS with pull-down RPD, coupling capacitor C2 from vdd through switch PS (on when released: gate on rst_i) so a recovering edge lifts the filter node and a falling edge starts its discharge, output IBN/IBP and ON/OP, rail-referenced clamp PK/NK/NKV that discharges flt when vdd falls below it} 0 -480 0 0 0.4 0.4 {}
C {sg13g2_pr/rppd.sym} 0 0 0 0 {name=RTP
model=rppd
w=1u
l=742.4u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 0 -30 0 0 {name=l1 lab=vdd}
C {devices/lab_pin.sym} 0 30 0 0 {name=l2 lab=vsense}
C {sg13g2_pr/rppd.sym} 300 0 0 0 {name=RB
model=rppd
w=1u
l=2321.5u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 300 -30 0 0 {name=l3 lab=vsense}
C {devices/lab_pin.sym} 300 30 0 0 {name=l4 lab=rb2}
C {sg13g2_pr/rppd.sym} 600 0 0 0 {name=RB2
model=rppd
w=1u
l=1391.7u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 600 -30 0 0 {name=l5 lab=rb2}
C {devices/lab_pin.sym} 600 30 0 0 {name=l6 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 900 0 0 0 {name=NSW
model=sg13_lv_nmos
w=20u
l=0.15u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 920 -30 0 0 {name=l7 lab=rb2}
C {devices/lab_pin.sym} 880 0 0 0 {name=l8 lab=cmp_b}
C {devices/lab_pin.sym} 920 30 0 0 {name=l9 lab=vss}
C {devices/lab_pin.sym} 920 0 0 0 {name=l10 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1200 0 0 0 {name=NL
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1220 -30 0 0 {name=l11 lab=na}
C {devices/lab_pin.sym} 1180 0 0 0 {name=l12 lab=vsense}
C {devices/lab_pin.sym} 1220 30 0 0 {name=l13 lab=tail}
C {devices/lab_pin.sym} 1220 0 0 0 {name=l14 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1500 0 0 0 {name=NR
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1520 -30 0 0 {name=l15 lab=oa}
C {devices/lab_pin.sym} 1480 0 0 0 {name=l16 lab=vref}
C {devices/lab_pin.sym} 1520 30 0 0 {name=l17 lab=tail}
C {devices/lab_pin.sym} 1520 0 0 0 {name=l18 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1800 0 0 0 {name=P1
model=sg13_lv_pmos
w=10u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1820 30 0 0 {name=l19 lab=na}
C {devices/lab_pin.sym} 1780 0 0 0 {name=l20 lab=na}
C {devices/lab_pin.sym} 1820 -30 0 0 {name=l21 lab=vdd}
C {devices/lab_pin.sym} 1820 0 0 0 {name=l22 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 2100 0 0 0 {name=P2
model=sg13_lv_pmos
w=10u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2120 30 0 0 {name=l23 lab=oa}
C {devices/lab_pin.sym} 2080 0 0 0 {name=l24 lab=na}
C {devices/lab_pin.sym} 2120 -30 0 0 {name=l25 lab=vdd}
C {devices/lab_pin.sym} 2120 0 0 0 {name=l26 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 0 400 0 0 {name=NT
model=sg13_lv_nmos
w=4u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 20 370 0 0 {name=l27 lab=tail}
C {devices/lab_pin.sym} -20 400 0 0 {name=l28 lab=nb}
C {devices/lab_pin.sym} 20 430 0 0 {name=l29 lab=vss}
C {devices/lab_pin.sym} 20 400 0 0 {name=l30 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 300 400 0 0 {name=NB
model=sg13_lv_nmos
w=2u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 320 370 0 0 {name=l31 lab=nb}
C {devices/lab_pin.sym} 280 400 0 0 {name=l32 lab=nb}
C {devices/lab_pin.sym} 320 430 0 0 {name=l33 lab=vss}
C {devices/lab_pin.sym} 320 400 0 0 {name=l34 lab=vss}
C {sg13g2_pr/rppd.sym} 600 400 0 0 {name=RBIAS
model=rppd
w=0.5u
l=2050u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 600 370 0 0 {name=l35 lab=vdd}
C {devices/lab_pin.sym} 600 430 0 0 {name=l36 lab=nb}
C {sg13g2_pr/sg13_lv_nmos.sym} 900 400 0 0 {name=CSN
model=sg13_lv_nmos
w=0.5u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 920 370 0 0 {name=l37 lab=cmp_b}
C {devices/lab_pin.sym} 880 400 0 0 {name=l38 lab=oa}
C {devices/lab_pin.sym} 920 430 0 0 {name=l39 lab=vss}
C {devices/lab_pin.sym} 920 400 0 0 {name=l40 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1200 400 0 0 {name=CSP
model=sg13_lv_pmos
w=10u
l=1u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1220 430 0 0 {name=l41 lab=cmp_b}
C {devices/lab_pin.sym} 1180 400 0 0 {name=l42 lab=oa}
C {devices/lab_pin.sym} 1220 370 0 0 {name=l43 lab=vdd}
C {devices/lab_pin.sym} 1220 400 0 0 {name=l44 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1500 400 0 0 {name=IANB
model=sg13_lv_nmos
w=7u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1520 370 0 0 {name=l45 lab=cmp}
C {devices/lab_pin.sym} 1480 400 0 0 {name=l46 lab=cmp_b}
C {devices/lab_pin.sym} 1520 430 0 0 {name=l47 lab=vss}
C {devices/lab_pin.sym} 1520 400 0 0 {name=l48 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1800 400 0 0 {name=IAPB
model=sg13_lv_pmos
w=3u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1820 430 0 0 {name=l49 lab=cmp}
C {devices/lab_pin.sym} 1780 400 0 0 {name=l50 lab=cmp_b}
C {devices/lab_pin.sym} 1820 370 0 0 {name=l51 lab=pu}
C {devices/lab_pin.sym} 1820 400 0 0 {name=l52 lab=vdd}
C {sg13g2_pr/rppd.sym} 2100 400 0 0 {name=RF
model=rppd
w=1u
l=550u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2100 370 0 0 {name=l53 lab=cmp}
C {devices/lab_pin.sym} 2100 430 0 0 {name=l54 lab=flt}
C {sg13g2_pr/rppd.sym} 0 800 0 0 {name=RPD
model=rppd
w=0.5u
l=6422.1u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 0 770 0 0 {name=l55 lab=flt}
C {devices/lab_pin.sym} 0 830 0 0 {name=l56 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 300 800 0 0 {name=CF
model=cap_cmim
w=38u
l=38u
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 300 770 0 0 {name=l57 lab=flt}
C {devices/lab_pin.sym} 300 830 0 0 {name=l58 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 300 1000 0 0 {name=C2
model=cap_cmim
w=70.71u
l=70.71u
m=2
spiceprefix=X}
C {devices/lab_pin.sym} 300 970 0 0 {name=l75 lab=vdd}
C {devices/lab_pin.sym} 300 1030 0 0 {name=l76 lab=c2}
C {sg13g2_pr/sg13_lv_pmos.sym} 600 1000 0 0 {name=PS
model=sg13_lv_pmos
w=4u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 620 1030 0 0 {name=l77 lab=flt}
C {devices/lab_pin.sym} 580 1000 0 0 {name=l78 lab=rst_i}
C {devices/lab_pin.sym} 620 970 0 0 {name=l79 lab=c2}
C {devices/lab_pin.sym} 620 1000 0 0 {name=l80 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 600 800 0 0 {name=IBN
model=sg13_lv_nmos
w=20u
l=0.5u
ng=1
m=8
spiceprefix=X}
C {devices/lab_pin.sym} 620 770 0 0 {name=l59 lab=rst_i}
C {devices/lab_pin.sym} 580 800 0 0 {name=l60 lab=flt}
C {devices/lab_pin.sym} 620 830 0 0 {name=l61 lab=vss}
C {devices/lab_pin.sym} 620 800 0 0 {name=l62 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 900 800 0 0 {name=IBP
model=sg13_lv_pmos
w=12u
l=0.5u
ng=1
m=12
spiceprefix=X}
C {devices/lab_pin.sym} 920 830 0 0 {name=l63 lab=rst_i}
C {devices/lab_pin.sym} 880 800 0 0 {name=l64 lab=flt}
C {devices/lab_pin.sym} 920 770 0 0 {name=l65 lab=vdd}
C {devices/lab_pin.sym} 920 800 0 0 {name=l66 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1200 800 0 0 {name=ON
model=sg13_lv_nmos
w=12u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1220 770 0 0 {name=l67 lab=rst_n}
C {devices/lab_pin.sym} 1180 800 0 0 {name=l68 lab=rst_i}
C {devices/lab_pin.sym} 1220 830 0 0 {name=l69 lab=vss}
C {devices/lab_pin.sym} 1220 800 0 0 {name=l70 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1500 800 0 0 {name=OP
model=sg13_lv_pmos
w=20u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1520 830 0 0 {name=l71 lab=rst_n}
C {devices/lab_pin.sym} 1480 800 0 0 {name=l72 lab=rst_i}
C {devices/lab_pin.sym} 1520 770 0 0 {name=l73 lab=vdd}
C {devices/lab_pin.sym} 1520 800 0 0 {name=l74 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 900 1000 0 0 {name=PK
model=sg13_lv_pmos
w=16u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 920 1030 0 0 {name=l81 lab=kx}
C {devices/lab_pin.sym} 880 1000 0 0 {name=l82 lab=vdd}
C {devices/lab_pin.sym} 920 970 0 0 {name=l83 lab=flt}
C {devices/lab_pin.sym} 920 1000 0 0 {name=l84 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1200 1000 0 0 {name=NK
model=sg13_lv_nmos
w=1u
l=2u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1220 970 0 0 {name=l85 lab=flt}
C {devices/lab_pin.sym} 1180 1000 0 0 {name=l86 lab=kx}
C {devices/lab_pin.sym} 1220 1030 0 0 {name=l87 lab=vss}
C {devices/lab_pin.sym} 1220 1000 0 0 {name=l88 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1500 1000 0 0 {name=NKV
model=sg13_lv_nmos
w=0.3u
l=4u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1520 970 0 0 {name=l89 lab=kx}
C {devices/lab_pin.sym} 1480 1000 0 0 {name=l90 lab=vdd}
C {devices/lab_pin.sym} 1520 1030 0 0 {name=l91 lab=vss}
C {devices/lab_pin.sym} 1520 1000 0 0 {name=l92 lab=vss}
C {sg13g2_pr/rppd.sym} 1800 1000 0 0 {name=RCHG
model=rppd
w=0.5u
l=3800u
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1800 970 0 0 {name=l93 lab=vdd}
C {devices/lab_pin.sym} 1800 1030 0 0 {name=l94 lab=pu}
C {sg13g2_pr/sg13_lv_pmos.sym} 2100 1000 0 0 {name=PBYP
model=sg13_lv_pmos
w=6u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 2120 1030 0 0 {name=l95 lab=pu}
C {devices/lab_pin.sym} 2080 1000 0 0 {name=l96 lab=rst_i}
C {devices/lab_pin.sym} 2120 970 0 0 {name=l97 lab=vdd}
C {devices/lab_pin.sym} 2120 1000 0 0 {name=l98 lab=vdd}
