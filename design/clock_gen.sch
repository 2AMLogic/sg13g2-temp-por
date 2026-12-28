v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} -200 -400 0 0 {name=pin0 lab=vdd}
C {devices/iopin.sym} -200 -360 0 0 {name=pin1 lab=vss}
C {devices/opin.sym} -200 -320 0 0 {name=pin2 lab=chop}
C {devices/opin.sym} -200 -280 0 0 {name=pin3 lab=p1}
C {devices/opin.sym} -200 -240 0 0 {name=pin4 lab=p2}
C {devices/opin.sym} -200 -200 0 0 {name=pin5 lab=p3}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 200 0 0 {name=I1P
model=sg13_lv_pmos
w=1.35u
l=2.0u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 230 0 0 {name=l0_0 lab=y}
C {devices/lab_pin.sym} 300 200 0 0 {name=l0_1 lab=x}
C {devices/lab_pin.sym} 340 170 0 0 {name=l0_2 lab=vdd}
C {devices/lab_pin.sym} 340 200 0 0 {name=l0_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 200 0 0 {name=I1N
model=sg13_lv_nmos
w=0.15u
l=2.0u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 170 0 0 {name=l1_0 lab=y}
C {devices/lab_pin.sym} 460 200 0 0 {name=l1_1 lab=x}
C {devices/lab_pin.sym} 500 230 0 0 {name=l1_2 lab=vss}
C {devices/lab_pin.sym} 500 200 0 0 {name=l1_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 200 0 0 {name=I2P
model=sg13_lv_pmos
w=0.45u
l=1.0u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 230 0 0 {name=l2_0 lab=z}
C {devices/lab_pin.sym} 620 200 0 0 {name=l2_1 lab=y}
C {devices/lab_pin.sym} 660 170 0 0 {name=l2_2 lab=vdd}
C {devices/lab_pin.sym} 660 200 0 0 {name=l2_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 200 0 0 {name=I2N
model=sg13_lv_nmos
w=0.15u
l=1.0u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 170 0 0 {name=l3_0 lab=z}
C {devices/lab_pin.sym} 780 200 0 0 {name=l3_1 lab=y}
C {devices/lab_pin.sym} 820 230 0 0 {name=l3_2 lab=vss}
C {devices/lab_pin.sym} 820 200 0 0 {name=l3_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 200 0 0 {name=I3P
model=sg13_lv_pmos
w=2.0u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 230 0 0 {name=l4_0 lab=clk}
C {devices/lab_pin.sym} 940 200 0 0 {name=l4_1 lab=z}
C {devices/lab_pin.sym} 980 170 0 0 {name=l4_2 lab=vdd}
C {devices/lab_pin.sym} 980 200 0 0 {name=l4_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 200 0 0 {name=I3N
model=sg13_lv_nmos
w=1.0u
l=0.5u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 170 0 0 {name=l5_0 lab=clk}
C {devices/lab_pin.sym} 1100 200 0 0 {name=l5_1 lab=z}
C {devices/lab_pin.sym} 1140 230 0 0 {name=l5_2 lab=vss}
C {devices/lab_pin.sym} 1140 200 0 0 {name=l5_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 200 0 0 {name=I4P
model=sg13_lv_pmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 230 0 0 {name=l6_0 lab=clkb}
C {devices/lab_pin.sym} 1260 200 0 0 {name=l6_1 lab=clk}
C {devices/lab_pin.sym} 1300 170 0 0 {name=l6_2 lab=vdd}
C {devices/lab_pin.sym} 1300 200 0 0 {name=l6_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 200 0 0 {name=I4N
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 170 0 0 {name=l7_0 lab=clkb}
C {devices/lab_pin.sym} 1420 200 0 0 {name=l7_1 lab=clk}
C {devices/lab_pin.sym} 1460 230 0 0 {name=l7_2 lab=vss}
C {devices/lab_pin.sym} 1460 200 0 0 {name=l7_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 200 0 0 {name=ct1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 170 0 0 {name=l8_0 lab=d}
C {devices/lab_pin.sym} 1580 200 0 0 {name=l8_1 lab=clkb}
C {devices/lab_pin.sym} 1620 230 0 0 {name=l8_2 lab=cm}
C {devices/lab_pin.sym} 1620 200 0 0 {name=l8_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 200 0 0 {name=ct1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 230 0 0 {name=l9_0 lab=d}
C {devices/lab_pin.sym} 1740 200 0 0 {name=l9_1 lab=clk}
C {devices/lab_pin.sym} 1780 170 0 0 {name=l9_2 lab=cm}
C {devices/lab_pin.sym} 1780 200 0 0 {name=l9_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 310 0 0 {name=ci1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 340 0 0 {name=l10_0 lab=cmb}
C {devices/lab_pin.sym} 300 310 0 0 {name=l10_1 lab=cm}
C {devices/lab_pin.sym} 340 280 0 0 {name=l10_2 lab=vdd}
C {devices/lab_pin.sym} 340 310 0 0 {name=l10_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 310 0 0 {name=ci1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 280 0 0 {name=l11_0 lab=cmb}
C {devices/lab_pin.sym} 460 310 0 0 {name=l11_1 lab=cm}
C {devices/lab_pin.sym} 500 340 0 0 {name=l11_2 lab=vss}
C {devices/lab_pin.sym} 500 310 0 0 {name=l11_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 310 0 0 {name=ci2P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 340 0 0 {name=l12_0 lab=cmh}
C {devices/lab_pin.sym} 620 310 0 0 {name=l12_1 lab=cmb}
C {devices/lab_pin.sym} 660 280 0 0 {name=l12_2 lab=vdd}
C {devices/lab_pin.sym} 660 310 0 0 {name=l12_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 310 0 0 {name=ci2N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 280 0 0 {name=l13_0 lab=cmh}
C {devices/lab_pin.sym} 780 310 0 0 {name=l13_1 lab=cmb}
C {devices/lab_pin.sym} 820 340 0 0 {name=l13_2 lab=vss}
C {devices/lab_pin.sym} 820 310 0 0 {name=l13_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 310 0 0 {name=ct2N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 280 0 0 {name=l14_0 lab=cmh}
C {devices/lab_pin.sym} 940 310 0 0 {name=l14_1 lab=clk}
C {devices/lab_pin.sym} 980 340 0 0 {name=l14_2 lab=cm}
C {devices/lab_pin.sym} 980 310 0 0 {name=l14_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 310 0 0 {name=ct2P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 340 0 0 {name=l15_0 lab=cmh}
C {devices/lab_pin.sym} 1100 310 0 0 {name=l15_1 lab=clkb}
C {devices/lab_pin.sym} 1140 280 0 0 {name=l15_2 lab=cm}
C {devices/lab_pin.sym} 1140 310 0 0 {name=l15_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 310 0 0 {name=ct3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 280 0 0 {name=l16_0 lab=cmb}
C {devices/lab_pin.sym} 1260 310 0 0 {name=l16_1 lab=clk}
C {devices/lab_pin.sym} 1300 340 0 0 {name=l16_2 lab=cs}
C {devices/lab_pin.sym} 1300 310 0 0 {name=l16_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 310 0 0 {name=ct3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 340 0 0 {name=l17_0 lab=cmb}
C {devices/lab_pin.sym} 1420 310 0 0 {name=l17_1 lab=clkb}
C {devices/lab_pin.sym} 1460 280 0 0 {name=l17_2 lab=cs}
C {devices/lab_pin.sym} 1460 310 0 0 {name=l17_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 310 0 0 {name=ci3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 340 0 0 {name=l18_0 lab=csb}
C {devices/lab_pin.sym} 1580 310 0 0 {name=l18_1 lab=cs}
C {devices/lab_pin.sym} 1620 280 0 0 {name=l18_2 lab=vdd}
C {devices/lab_pin.sym} 1620 310 0 0 {name=l18_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 310 0 0 {name=ci3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 280 0 0 {name=l19_0 lab=csb}
C {devices/lab_pin.sym} 1740 310 0 0 {name=l19_1 lab=cs}
C {devices/lab_pin.sym} 1780 340 0 0 {name=l19_2 lab=vss}
C {devices/lab_pin.sym} 1780 310 0 0 {name=l19_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 420 0 0 {name=ci4P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 450 0 0 {name=l20_0 lab=csh}
C {devices/lab_pin.sym} 300 420 0 0 {name=l20_1 lab=csb}
C {devices/lab_pin.sym} 340 390 0 0 {name=l20_2 lab=vdd}
C {devices/lab_pin.sym} 340 420 0 0 {name=l20_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 420 0 0 {name=ci4N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 390 0 0 {name=l21_0 lab=csh}
C {devices/lab_pin.sym} 460 420 0 0 {name=l21_1 lab=csb}
C {devices/lab_pin.sym} 500 450 0 0 {name=l21_2 lab=vss}
C {devices/lab_pin.sym} 500 420 0 0 {name=l21_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 420 0 0 {name=ct4N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 390 0 0 {name=l22_0 lab=csh}
C {devices/lab_pin.sym} 620 420 0 0 {name=l22_1 lab=clkb}
C {devices/lab_pin.sym} 660 450 0 0 {name=l22_2 lab=cs}
C {devices/lab_pin.sym} 660 420 0 0 {name=l22_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 420 0 0 {name=ct4P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 450 0 0 {name=l23_0 lab=csh}
C {devices/lab_pin.sym} 780 420 0 0 {name=l23_1 lab=clk}
C {devices/lab_pin.sym} 820 390 0 0 {name=l23_2 lab=cs}
C {devices/lab_pin.sym} 820 420 0 0 {name=l23_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 420 0 0 {name=I7P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 450 0 0 {name=l24_0 lab=d}
C {devices/lab_pin.sym} 940 420 0 0 {name=l24_1 lab=csb}
C {devices/lab_pin.sym} 980 390 0 0 {name=l24_2 lab=vdd}
C {devices/lab_pin.sym} 980 420 0 0 {name=l24_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 420 0 0 {name=I7N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 390 0 0 {name=l25_0 lab=d}
C {devices/lab_pin.sym} 1100 420 0 0 {name=l25_1 lab=csb}
C {devices/lab_pin.sym} 1140 450 0 0 {name=l25_2 lab=vss}
C {devices/lab_pin.sym} 1140 420 0 0 {name=l25_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 420 0 0 {name=I8P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 450 0 0 {name=l26_0 lab=chopb}
C {devices/lab_pin.sym} 1260 420 0 0 {name=l26_1 lab=csb}
C {devices/lab_pin.sym} 1300 390 0 0 {name=l26_2 lab=vdd}
C {devices/lab_pin.sym} 1300 420 0 0 {name=l26_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 420 0 0 {name=I8N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 390 0 0 {name=l27_0 lab=chopb}
C {devices/lab_pin.sym} 1420 420 0 0 {name=l27_1 lab=csb}
C {devices/lab_pin.sym} 1460 450 0 0 {name=l27_2 lab=vss}
C {devices/lab_pin.sym} 1460 420 0 0 {name=l27_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 420 0 0 {name=I9P
model=sg13_lv_pmos
w=4.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 450 0 0 {name=l28_0 lab=chop}
C {devices/lab_pin.sym} 1580 420 0 0 {name=l28_1 lab=chopb}
C {devices/lab_pin.sym} 1620 390 0 0 {name=l28_2 lab=vdd}
C {devices/lab_pin.sym} 1620 420 0 0 {name=l28_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 420 0 0 {name=I9N
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 390 0 0 {name=l29_0 lab=chop}
C {devices/lab_pin.sym} 1740 420 0 0 {name=l29_1 lab=chopb}
C {devices/lab_pin.sym} 1780 450 0 0 {name=l29_2 lab=vss}
C {devices/lab_pin.sym} 1780 420 0 0 {name=l29_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 530 0 0 {name=at1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 500 0 0 {name=l30_0 lab=ad}
C {devices/lab_pin.sym} 300 530 0 0 {name=l30_1 lab=chopb}
C {devices/lab_pin.sym} 340 560 0 0 {name=l30_2 lab=am}
C {devices/lab_pin.sym} 340 530 0 0 {name=l30_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 530 0 0 {name=at1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 560 0 0 {name=l31_0 lab=ad}
C {devices/lab_pin.sym} 460 530 0 0 {name=l31_1 lab=chop}
C {devices/lab_pin.sym} 500 500 0 0 {name=l31_2 lab=am}
C {devices/lab_pin.sym} 500 530 0 0 {name=l31_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 530 0 0 {name=ai1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 560 0 0 {name=l32_0 lab=amb}
C {devices/lab_pin.sym} 620 530 0 0 {name=l32_1 lab=am}
C {devices/lab_pin.sym} 660 500 0 0 {name=l32_2 lab=vdd}
C {devices/lab_pin.sym} 660 530 0 0 {name=l32_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 530 0 0 {name=ai1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 500 0 0 {name=l33_0 lab=amb}
C {devices/lab_pin.sym} 780 530 0 0 {name=l33_1 lab=am}
C {devices/lab_pin.sym} 820 560 0 0 {name=l33_2 lab=vss}
C {devices/lab_pin.sym} 820 530 0 0 {name=l33_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 530 0 0 {name=ai2P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 560 0 0 {name=l34_0 lab=amh}
C {devices/lab_pin.sym} 940 530 0 0 {name=l34_1 lab=amb}
C {devices/lab_pin.sym} 980 500 0 0 {name=l34_2 lab=vdd}
C {devices/lab_pin.sym} 980 530 0 0 {name=l34_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 530 0 0 {name=ai2N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 500 0 0 {name=l35_0 lab=amh}
C {devices/lab_pin.sym} 1100 530 0 0 {name=l35_1 lab=amb}
C {devices/lab_pin.sym} 1140 560 0 0 {name=l35_2 lab=vss}
C {devices/lab_pin.sym} 1140 530 0 0 {name=l35_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 530 0 0 {name=at2N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 500 0 0 {name=l36_0 lab=amh}
C {devices/lab_pin.sym} 1260 530 0 0 {name=l36_1 lab=chop}
C {devices/lab_pin.sym} 1300 560 0 0 {name=l36_2 lab=am}
C {devices/lab_pin.sym} 1300 530 0 0 {name=l36_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 530 0 0 {name=at2P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 560 0 0 {name=l37_0 lab=amh}
C {devices/lab_pin.sym} 1420 530 0 0 {name=l37_1 lab=chopb}
C {devices/lab_pin.sym} 1460 500 0 0 {name=l37_2 lab=am}
C {devices/lab_pin.sym} 1460 530 0 0 {name=l37_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 530 0 0 {name=at3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 500 0 0 {name=l38_0 lab=amb}
C {devices/lab_pin.sym} 1580 530 0 0 {name=l38_1 lab=chop}
C {devices/lab_pin.sym} 1620 560 0 0 {name=l38_2 lab=as}
C {devices/lab_pin.sym} 1620 530 0 0 {name=l38_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 530 0 0 {name=at3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 560 0 0 {name=l39_0 lab=amb}
C {devices/lab_pin.sym} 1740 530 0 0 {name=l39_1 lab=chopb}
C {devices/lab_pin.sym} 1780 500 0 0 {name=l39_2 lab=as}
C {devices/lab_pin.sym} 1780 530 0 0 {name=l39_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 640 0 0 {name=ai3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 670 0 0 {name=l40_0 lab=asb}
C {devices/lab_pin.sym} 300 640 0 0 {name=l40_1 lab=as}
C {devices/lab_pin.sym} 340 610 0 0 {name=l40_2 lab=vdd}
C {devices/lab_pin.sym} 340 640 0 0 {name=l40_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 640 0 0 {name=ai3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 610 0 0 {name=l41_0 lab=asb}
C {devices/lab_pin.sym} 460 640 0 0 {name=l41_1 lab=as}
C {devices/lab_pin.sym} 500 670 0 0 {name=l41_2 lab=vss}
C {devices/lab_pin.sym} 500 640 0 0 {name=l41_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 640 0 0 {name=ai4P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 670 0 0 {name=l42_0 lab=ash}
C {devices/lab_pin.sym} 620 640 0 0 {name=l42_1 lab=asb}
C {devices/lab_pin.sym} 660 610 0 0 {name=l42_2 lab=vdd}
C {devices/lab_pin.sym} 660 640 0 0 {name=l42_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 640 0 0 {name=ai4N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 610 0 0 {name=l43_0 lab=ash}
C {devices/lab_pin.sym} 780 640 0 0 {name=l43_1 lab=asb}
C {devices/lab_pin.sym} 820 670 0 0 {name=l43_2 lab=vss}
C {devices/lab_pin.sym} 820 640 0 0 {name=l43_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 640 0 0 {name=at4N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 610 0 0 {name=l44_0 lab=ash}
C {devices/lab_pin.sym} 940 640 0 0 {name=l44_1 lab=chopb}
C {devices/lab_pin.sym} 980 670 0 0 {name=l44_2 lab=as}
C {devices/lab_pin.sym} 980 640 0 0 {name=l44_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 640 0 0 {name=at4P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 670 0 0 {name=l45_0 lab=ash}
C {devices/lab_pin.sym} 1100 640 0 0 {name=l45_1 lab=chop}
C {devices/lab_pin.sym} 1140 610 0 0 {name=l45_2 lab=as}
C {devices/lab_pin.sym} 1140 640 0 0 {name=l45_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 640 0 0 {name=I12P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 670 0 0 {name=l46_0 lab=ad}
C {devices/lab_pin.sym} 1260 640 0 0 {name=l46_1 lab=asb}
C {devices/lab_pin.sym} 1300 610 0 0 {name=l46_2 lab=vdd}
C {devices/lab_pin.sym} 1300 640 0 0 {name=l46_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 640 0 0 {name=I12N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 610 0 0 {name=l47_0 lab=ad}
C {devices/lab_pin.sym} 1420 640 0 0 {name=l47_1 lab=asb}
C {devices/lab_pin.sym} 1460 670 0 0 {name=l47_2 lab=vss}
C {devices/lab_pin.sym} 1460 640 0 0 {name=l47_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 640 0 0 {name=bt1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 610 0 0 {name=l48_0 lab=bd}
C {devices/lab_pin.sym} 1580 640 0 0 {name=l48_1 lab=chopb}
C {devices/lab_pin.sym} 1620 670 0 0 {name=l48_2 lab=bm}
C {devices/lab_pin.sym} 1620 640 0 0 {name=l48_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 640 0 0 {name=bt1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 670 0 0 {name=l49_0 lab=bd}
C {devices/lab_pin.sym} 1740 640 0 0 {name=l49_1 lab=chop}
C {devices/lab_pin.sym} 1780 610 0 0 {name=l49_2 lab=bm}
C {devices/lab_pin.sym} 1780 640 0 0 {name=l49_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 750 0 0 {name=bi1P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 780 0 0 {name=l50_0 lab=bmb}
C {devices/lab_pin.sym} 300 750 0 0 {name=l50_1 lab=bm}
C {devices/lab_pin.sym} 340 720 0 0 {name=l50_2 lab=vdd}
C {devices/lab_pin.sym} 340 750 0 0 {name=l50_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 750 0 0 {name=bi1N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 720 0 0 {name=l51_0 lab=bmb}
C {devices/lab_pin.sym} 460 750 0 0 {name=l51_1 lab=bm}
C {devices/lab_pin.sym} 500 780 0 0 {name=l51_2 lab=vss}
C {devices/lab_pin.sym} 500 750 0 0 {name=l51_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 750 0 0 {name=bi2P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 780 0 0 {name=l52_0 lab=bmh}
C {devices/lab_pin.sym} 620 750 0 0 {name=l52_1 lab=bmb}
C {devices/lab_pin.sym} 660 720 0 0 {name=l52_2 lab=vdd}
C {devices/lab_pin.sym} 660 750 0 0 {name=l52_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 750 0 0 {name=bi2N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 720 0 0 {name=l53_0 lab=bmh}
C {devices/lab_pin.sym} 780 750 0 0 {name=l53_1 lab=bmb}
C {devices/lab_pin.sym} 820 780 0 0 {name=l53_2 lab=vss}
C {devices/lab_pin.sym} 820 750 0 0 {name=l53_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 750 0 0 {name=bt2N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 720 0 0 {name=l54_0 lab=bmh}
C {devices/lab_pin.sym} 940 750 0 0 {name=l54_1 lab=chop}
C {devices/lab_pin.sym} 980 780 0 0 {name=l54_2 lab=bm}
C {devices/lab_pin.sym} 980 750 0 0 {name=l54_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 750 0 0 {name=bt2P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 780 0 0 {name=l55_0 lab=bmh}
C {devices/lab_pin.sym} 1100 750 0 0 {name=l55_1 lab=chopb}
C {devices/lab_pin.sym} 1140 720 0 0 {name=l55_2 lab=bm}
C {devices/lab_pin.sym} 1140 750 0 0 {name=l55_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 750 0 0 {name=bt3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 720 0 0 {name=l56_0 lab=bmb}
C {devices/lab_pin.sym} 1260 750 0 0 {name=l56_1 lab=chop}
C {devices/lab_pin.sym} 1300 780 0 0 {name=l56_2 lab=bs}
C {devices/lab_pin.sym} 1300 750 0 0 {name=l56_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 750 0 0 {name=bt3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 780 0 0 {name=l57_0 lab=bmb}
C {devices/lab_pin.sym} 1420 750 0 0 {name=l57_1 lab=chopb}
C {devices/lab_pin.sym} 1460 720 0 0 {name=l57_2 lab=bs}
C {devices/lab_pin.sym} 1460 750 0 0 {name=l57_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 750 0 0 {name=bi3P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 780 0 0 {name=l58_0 lab=bsb}
C {devices/lab_pin.sym} 1580 750 0 0 {name=l58_1 lab=bs}
C {devices/lab_pin.sym} 1620 720 0 0 {name=l58_2 lab=vdd}
C {devices/lab_pin.sym} 1620 750 0 0 {name=l58_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 750 0 0 {name=bi3N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 720 0 0 {name=l59_0 lab=bsb}
C {devices/lab_pin.sym} 1740 750 0 0 {name=l59_1 lab=bs}
C {devices/lab_pin.sym} 1780 780 0 0 {name=l59_2 lab=vss}
C {devices/lab_pin.sym} 1780 750 0 0 {name=l59_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 860 0 0 {name=bi4P
model=sg13_lv_pmos
w=0.6u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 890 0 0 {name=l60_0 lab=bsh}
C {devices/lab_pin.sym} 300 860 0 0 {name=l60_1 lab=bsb}
C {devices/lab_pin.sym} 340 830 0 0 {name=l60_2 lab=vdd}
C {devices/lab_pin.sym} 340 860 0 0 {name=l60_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 860 0 0 {name=bi4N
model=sg13_lv_nmos
w=0.3u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 830 0 0 {name=l61_0 lab=bsh}
C {devices/lab_pin.sym} 460 860 0 0 {name=l61_1 lab=bsb}
C {devices/lab_pin.sym} 500 890 0 0 {name=l61_2 lab=vss}
C {devices/lab_pin.sym} 500 860 0 0 {name=l61_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 860 0 0 {name=bt4N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 830 0 0 {name=l62_0 lab=bsh}
C {devices/lab_pin.sym} 620 860 0 0 {name=l62_1 lab=chopb}
C {devices/lab_pin.sym} 660 890 0 0 {name=l62_2 lab=bs}
C {devices/lab_pin.sym} 660 860 0 0 {name=l62_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 860 0 0 {name=bt4P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 890 0 0 {name=l63_0 lab=bsh}
C {devices/lab_pin.sym} 780 860 0 0 {name=l63_1 lab=chop}
C {devices/lab_pin.sym} 820 830 0 0 {name=l63_2 lab=bs}
C {devices/lab_pin.sym} 820 860 0 0 {name=l63_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 860 0 0 {name=X1P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 890 0 0 {name=l64_0 lab=xn1}
C {devices/lab_pin.sym} 940 860 0 0 {name=l64_1 lab=asb}
C {devices/lab_pin.sym} 980 830 0 0 {name=l64_2 lab=vdd}
C {devices/lab_pin.sym} 980 860 0 0 {name=l64_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 860 0 0 {name=X1P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 890 0 0 {name=l65_0 lab=xn1}
C {devices/lab_pin.sym} 1100 860 0 0 {name=l65_1 lab=bsb}
C {devices/lab_pin.sym} 1140 830 0 0 {name=l65_2 lab=vdd}
C {devices/lab_pin.sym} 1140 860 0 0 {name=l65_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 860 0 0 {name=X1N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 830 0 0 {name=l66_0 lab=xn1}
C {devices/lab_pin.sym} 1260 860 0 0 {name=l66_1 lab=asb}
C {devices/lab_pin.sym} 1300 890 0 0 {name=l66_2 lab=X1m1}
C {devices/lab_pin.sym} 1300 860 0 0 {name=l66_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 860 0 0 {name=X1N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 830 0 0 {name=l67_0 lab=X1m1}
C {devices/lab_pin.sym} 1420 860 0 0 {name=l67_1 lab=bsb}
C {devices/lab_pin.sym} 1460 890 0 0 {name=l67_2 lab=vss}
C {devices/lab_pin.sym} 1460 860 0 0 {name=l67_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 860 0 0 {name=X2P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 890 0 0 {name=l68_0 lab=xn2}
C {devices/lab_pin.sym} 1580 860 0 0 {name=l68_1 lab=asb}
C {devices/lab_pin.sym} 1620 830 0 0 {name=l68_2 lab=vdd}
C {devices/lab_pin.sym} 1620 860 0 0 {name=l68_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1760 860 0 0 {name=X2P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 890 0 0 {name=l69_0 lab=xn2}
C {devices/lab_pin.sym} 1740 860 0 0 {name=l69_1 lab=xn1}
C {devices/lab_pin.sym} 1780 830 0 0 {name=l69_2 lab=vdd}
C {devices/lab_pin.sym} 1780 860 0 0 {name=l69_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 970 0 0 {name=X2N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 940 0 0 {name=l70_0 lab=xn2}
C {devices/lab_pin.sym} 300 970 0 0 {name=l70_1 lab=asb}
C {devices/lab_pin.sym} 340 1000 0 0 {name=l70_2 lab=X2m1}
C {devices/lab_pin.sym} 340 970 0 0 {name=l70_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 970 0 0 {name=X2N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 940 0 0 {name=l71_0 lab=X2m1}
C {devices/lab_pin.sym} 460 970 0 0 {name=l71_1 lab=xn1}
C {devices/lab_pin.sym} 500 1000 0 0 {name=l71_2 lab=vss}
C {devices/lab_pin.sym} 500 970 0 0 {name=l71_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 970 0 0 {name=X3P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1000 0 0 {name=l72_0 lab=xn3}
C {devices/lab_pin.sym} 620 970 0 0 {name=l72_1 lab=bsb}
C {devices/lab_pin.sym} 660 940 0 0 {name=l72_2 lab=vdd}
C {devices/lab_pin.sym} 660 970 0 0 {name=l72_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 970 0 0 {name=X3P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1000 0 0 {name=l73_0 lab=xn3}
C {devices/lab_pin.sym} 780 970 0 0 {name=l73_1 lab=xn1}
C {devices/lab_pin.sym} 820 940 0 0 {name=l73_2 lab=vdd}
C {devices/lab_pin.sym} 820 970 0 0 {name=l73_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 970 0 0 {name=X3N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 940 0 0 {name=l74_0 lab=xn3}
C {devices/lab_pin.sym} 940 970 0 0 {name=l74_1 lab=bsb}
C {devices/lab_pin.sym} 980 1000 0 0 {name=l74_2 lab=X3m1}
C {devices/lab_pin.sym} 980 970 0 0 {name=l74_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 970 0 0 {name=X3N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 940 0 0 {name=l75_0 lab=X3m1}
C {devices/lab_pin.sym} 1100 970 0 0 {name=l75_1 lab=xn1}
C {devices/lab_pin.sym} 1140 1000 0 0 {name=l75_2 lab=vss}
C {devices/lab_pin.sym} 1140 970 0 0 {name=l75_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 970 0 0 {name=X4P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1000 0 0 {name=l76_0 lab=bd}
C {devices/lab_pin.sym} 1260 970 0 0 {name=l76_1 lab=xn2}
C {devices/lab_pin.sym} 1300 940 0 0 {name=l76_2 lab=vdd}
C {devices/lab_pin.sym} 1300 970 0 0 {name=l76_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 970 0 0 {name=X4P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1000 0 0 {name=l77_0 lab=bd}
C {devices/lab_pin.sym} 1420 970 0 0 {name=l77_1 lab=xn3}
C {devices/lab_pin.sym} 1460 940 0 0 {name=l77_2 lab=vdd}
C {devices/lab_pin.sym} 1460 970 0 0 {name=l77_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 970 0 0 {name=X4N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 940 0 0 {name=l78_0 lab=bd}
C {devices/lab_pin.sym} 1580 970 0 0 {name=l78_1 lab=xn2}
C {devices/lab_pin.sym} 1620 1000 0 0 {name=l78_2 lab=X4m1}
C {devices/lab_pin.sym} 1620 970 0 0 {name=l78_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 970 0 0 {name=X4N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 940 0 0 {name=l79_0 lab=X4m1}
C {devices/lab_pin.sym} 1740 970 0 0 {name=l79_1 lab=xn3}
C {devices/lab_pin.sym} 1780 1000 0 0 {name=l79_2 lab=vss}
C {devices/lab_pin.sym} 1780 970 0 0 {name=l79_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 1080 0 0 {name=I23P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1110 0 0 {name=l80_0 lab=q1d}
C {devices/lab_pin.sym} 300 1080 0 0 {name=l80_1 lab=bsb}
C {devices/lab_pin.sym} 340 1050 0 0 {name=l80_2 lab=vdd}
C {devices/lab_pin.sym} 340 1080 0 0 {name=l80_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1080 0 0 {name=I23N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1050 0 0 {name=l81_0 lab=q1d}
C {devices/lab_pin.sym} 460 1080 0 0 {name=l81_1 lab=bsb}
C {devices/lab_pin.sym} 500 1110 0 0 {name=l81_2 lab=vss}
C {devices/lab_pin.sym} 500 1080 0 0 {name=l81_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 1080 0 0 {name=R1P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1110 0 0 {name=l82_0 lab=R1p1}
C {devices/lab_pin.sym} 620 1080 0 0 {name=l82_1 lab=asb}
C {devices/lab_pin.sym} 660 1050 0 0 {name=l82_2 lab=vdd}
C {devices/lab_pin.sym} 660 1080 0 0 {name=l82_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1080 0 0 {name=R1P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1110 0 0 {name=l83_0 lab=r1}
C {devices/lab_pin.sym} 780 1080 0 0 {name=l83_1 lab=bsb}
C {devices/lab_pin.sym} 820 1050 0 0 {name=l83_2 lab=R1p1}
C {devices/lab_pin.sym} 820 1080 0 0 {name=l83_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 960 1080 0 0 {name=R1N1
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1050 0 0 {name=l84_0 lab=r1}
C {devices/lab_pin.sym} 940 1080 0 0 {name=l84_1 lab=asb}
C {devices/lab_pin.sym} 980 1110 0 0 {name=l84_2 lab=vss}
C {devices/lab_pin.sym} 980 1080 0 0 {name=l84_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 1080 0 0 {name=R1N2
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1050 0 0 {name=l85_0 lab=r1}
C {devices/lab_pin.sym} 1100 1080 0 0 {name=l85_1 lab=bsb}
C {devices/lab_pin.sym} 1140 1110 0 0 {name=l85_2 lab=vss}
C {devices/lab_pin.sym} 1140 1080 0 0 {name=l85_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 1080 0 0 {name=R2P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1110 0 0 {name=l86_0 lab=r2n}
C {devices/lab_pin.sym} 1260 1080 0 0 {name=l86_1 lab=asb}
C {devices/lab_pin.sym} 1300 1050 0 0 {name=l86_2 lab=vdd}
C {devices/lab_pin.sym} 1300 1080 0 0 {name=l86_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 1080 0 0 {name=R2P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1110 0 0 {name=l87_0 lab=r2n}
C {devices/lab_pin.sym} 1420 1080 0 0 {name=l87_1 lab=q1d}
C {devices/lab_pin.sym} 1460 1050 0 0 {name=l87_2 lab=vdd}
C {devices/lab_pin.sym} 1460 1080 0 0 {name=l87_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 1080 0 0 {name=R2N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 1050 0 0 {name=l88_0 lab=r2n}
C {devices/lab_pin.sym} 1580 1080 0 0 {name=l88_1 lab=asb}
C {devices/lab_pin.sym} 1620 1110 0 0 {name=l88_2 lab=R2m1}
C {devices/lab_pin.sym} 1620 1080 0 0 {name=l88_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 1080 0 0 {name=R2N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 1050 0 0 {name=l89_0 lab=R2m1}
C {devices/lab_pin.sym} 1740 1080 0 0 {name=l89_1 lab=q1d}
C {devices/lab_pin.sym} 1780 1110 0 0 {name=l89_2 lab=vss}
C {devices/lab_pin.sym} 1780 1080 0 0 {name=l89_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 1190 0 0 {name=I28P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1220 0 0 {name=l90_0 lab=r2}
C {devices/lab_pin.sym} 300 1190 0 0 {name=l90_1 lab=r2n}
C {devices/lab_pin.sym} 340 1160 0 0 {name=l90_2 lab=vdd}
C {devices/lab_pin.sym} 340 1190 0 0 {name=l90_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1190 0 0 {name=I28N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1160 0 0 {name=l91_0 lab=r2}
C {devices/lab_pin.sym} 460 1190 0 0 {name=l91_1 lab=r2n}
C {devices/lab_pin.sym} 500 1220 0 0 {name=l91_2 lab=vss}
C {devices/lab_pin.sym} 500 1190 0 0 {name=l91_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 1190 0 0 {name=I29P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1220 0 0 {name=l92_0 lab=r1b}
C {devices/lab_pin.sym} 620 1190 0 0 {name=l92_1 lab=r1}
C {devices/lab_pin.sym} 660 1160 0 0 {name=l92_2 lab=vdd}
C {devices/lab_pin.sym} 660 1190 0 0 {name=l92_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 1190 0 0 {name=I29N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1160 0 0 {name=l93_0 lab=r1b}
C {devices/lab_pin.sym} 780 1190 0 0 {name=l93_1 lab=r1}
C {devices/lab_pin.sym} 820 1220 0 0 {name=l93_2 lab=vss}
C {devices/lab_pin.sym} 820 1190 0 0 {name=l93_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 1190 0 0 {name=I30P
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1220 0 0 {name=l94_0 lab=r2b}
C {devices/lab_pin.sym} 940 1190 0 0 {name=l94_1 lab=r2}
C {devices/lab_pin.sym} 980 1160 0 0 {name=l94_2 lab=vdd}
C {devices/lab_pin.sym} 980 1190 0 0 {name=l94_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 1190 0 0 {name=I30N
model=sg13_lv_nmos
w=0.5u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1160 0 0 {name=l95_0 lab=r2b}
C {devices/lab_pin.sym} 1100 1190 0 0 {name=l95_1 lab=r2}
C {devices/lab_pin.sym} 1140 1220 0 0 {name=l95_2 lab=vss}
C {devices/lab_pin.sym} 1140 1190 0 0 {name=l95_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 1190 0 0 {name=K1P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1220 0 0 {name=l96_0 lab=p1n}
C {devices/lab_pin.sym} 1260 1190 0 0 {name=l96_1 lab=r1}
C {devices/lab_pin.sym} 1300 1160 0 0 {name=l96_2 lab=vdd}
C {devices/lab_pin.sym} 1300 1190 0 0 {name=l96_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1440 1190 0 0 {name=K1P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1220 0 0 {name=l97_0 lab=p1n}
C {devices/lab_pin.sym} 1420 1190 0 0 {name=l97_1 lab=r2b}
C {devices/lab_pin.sym} 1460 1160 0 0 {name=l97_2 lab=vdd}
C {devices/lab_pin.sym} 1460 1190 0 0 {name=l97_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 1190 0 0 {name=K1P3
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 1220 0 0 {name=l98_0 lab=p1n}
C {devices/lab_pin.sym} 1580 1190 0 0 {name=l98_1 lab=q1d}
C {devices/lab_pin.sym} 1620 1160 0 0 {name=l98_2 lab=vdd}
C {devices/lab_pin.sym} 1620 1190 0 0 {name=l98_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 1190 0 0 {name=K1N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 1160 0 0 {name=l99_0 lab=p1n}
C {devices/lab_pin.sym} 1740 1190 0 0 {name=l99_1 lab=r1}
C {devices/lab_pin.sym} 1780 1220 0 0 {name=l99_2 lab=K1m1}
C {devices/lab_pin.sym} 1780 1190 0 0 {name=l99_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 320 1300 0 0 {name=K1N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1270 0 0 {name=l100_0 lab=K1m1}
C {devices/lab_pin.sym} 300 1300 0 0 {name=l100_1 lab=r2b}
C {devices/lab_pin.sym} 340 1330 0 0 {name=l100_2 lab=K1m2}
C {devices/lab_pin.sym} 340 1300 0 0 {name=l100_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1300 0 0 {name=K1N3
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1270 0 0 {name=l101_0 lab=K1m2}
C {devices/lab_pin.sym} 460 1300 0 0 {name=l101_1 lab=q1d}
C {devices/lab_pin.sym} 500 1330 0 0 {name=l101_2 lab=vss}
C {devices/lab_pin.sym} 500 1300 0 0 {name=l101_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 1300 0 0 {name=I35P
model=sg13_lv_pmos
w=4.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1330 0 0 {name=l102_0 lab=p1}
C {devices/lab_pin.sym} 620 1300 0 0 {name=l102_1 lab=p1n}
C {devices/lab_pin.sym} 660 1270 0 0 {name=l102_2 lab=vdd}
C {devices/lab_pin.sym} 660 1300 0 0 {name=l102_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 800 1300 0 0 {name=I35N
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1270 0 0 {name=l103_0 lab=p1}
C {devices/lab_pin.sym} 780 1300 0 0 {name=l103_1 lab=p1n}
C {devices/lab_pin.sym} 820 1330 0 0 {name=l103_2 lab=vss}
C {devices/lab_pin.sym} 820 1300 0 0 {name=l103_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 1300 0 0 {name=K2P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1330 0 0 {name=l104_0 lab=p2n}
C {devices/lab_pin.sym} 940 1300 0 0 {name=l104_1 lab=r2}
C {devices/lab_pin.sym} 980 1270 0 0 {name=l104_2 lab=vdd}
C {devices/lab_pin.sym} 980 1300 0 0 {name=l104_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 1300 0 0 {name=K2P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1330 0 0 {name=l105_0 lab=p2n}
C {devices/lab_pin.sym} 1100 1300 0 0 {name=l105_1 lab=r1b}
C {devices/lab_pin.sym} 1140 1270 0 0 {name=l105_2 lab=vdd}
C {devices/lab_pin.sym} 1140 1300 0 0 {name=l105_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 1280 1300 0 0 {name=K2P3
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1330 0 0 {name=l106_0 lab=p2n}
C {devices/lab_pin.sym} 1260 1300 0 0 {name=l106_1 lab=q1d}
C {devices/lab_pin.sym} 1300 1270 0 0 {name=l106_2 lab=vdd}
C {devices/lab_pin.sym} 1300 1300 0 0 {name=l106_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 1300 0 0 {name=K2N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1270 0 0 {name=l107_0 lab=p2n}
C {devices/lab_pin.sym} 1420 1300 0 0 {name=l107_1 lab=r2}
C {devices/lab_pin.sym} 1460 1330 0 0 {name=l107_2 lab=K2m1}
C {devices/lab_pin.sym} 1460 1300 0 0 {name=l107_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1600 1300 0 0 {name=K2N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 1270 0 0 {name=l108_0 lab=K2m1}
C {devices/lab_pin.sym} 1580 1300 0 0 {name=l108_1 lab=r1b}
C {devices/lab_pin.sym} 1620 1330 0 0 {name=l108_2 lab=K2m2}
C {devices/lab_pin.sym} 1620 1300 0 0 {name=l108_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 1300 0 0 {name=K2N3
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 1270 0 0 {name=l109_0 lab=K2m2}
C {devices/lab_pin.sym} 1740 1300 0 0 {name=l109_1 lab=q1d}
C {devices/lab_pin.sym} 1780 1330 0 0 {name=l109_2 lab=vss}
C {devices/lab_pin.sym} 1780 1300 0 0 {name=l109_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 1410 0 0 {name=I39P
model=sg13_lv_pmos
w=4.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 340 1440 0 0 {name=l110_0 lab=p2}
C {devices/lab_pin.sym} 300 1410 0 0 {name=l110_1 lab=p2n}
C {devices/lab_pin.sym} 340 1380 0 0 {name=l110_2 lab=vdd}
C {devices/lab_pin.sym} 340 1410 0 0 {name=l110_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 480 1410 0 0 {name=I39N
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 500 1380 0 0 {name=l111_0 lab=p2}
C {devices/lab_pin.sym} 460 1410 0 0 {name=l111_1 lab=p2n}
C {devices/lab_pin.sym} 500 1440 0 0 {name=l111_2 lab=vss}
C {devices/lab_pin.sym} 500 1410 0 0 {name=l111_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 1410 0 0 {name=K3P1
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 660 1440 0 0 {name=l112_0 lab=p3n}
C {devices/lab_pin.sym} 620 1410 0 0 {name=l112_1 lab=bsb}
C {devices/lab_pin.sym} 660 1380 0 0 {name=l112_2 lab=vdd}
C {devices/lab_pin.sym} 660 1410 0 0 {name=l112_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 800 1410 0 0 {name=K3P2
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 820 1440 0 0 {name=l113_0 lab=p3n}
C {devices/lab_pin.sym} 780 1410 0 0 {name=l113_1 lab=r1b}
C {devices/lab_pin.sym} 820 1380 0 0 {name=l113_2 lab=vdd}
C {devices/lab_pin.sym} 820 1410 0 0 {name=l113_3 lab=vdd}
C {sg13g2_pr/sg13_lv_pmos.sym} 960 1410 0 0 {name=K3P3
model=sg13_lv_pmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 980 1440 0 0 {name=l114_0 lab=p3n}
C {devices/lab_pin.sym} 940 1410 0 0 {name=l114_1 lab=r2b}
C {devices/lab_pin.sym} 980 1380 0 0 {name=l114_2 lab=vdd}
C {devices/lab_pin.sym} 980 1410 0 0 {name=l114_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 1410 0 0 {name=K3N1
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1140 1380 0 0 {name=l115_0 lab=p3n}
C {devices/lab_pin.sym} 1100 1410 0 0 {name=l115_1 lab=bsb}
C {devices/lab_pin.sym} 1140 1440 0 0 {name=l115_2 lab=K3m1}
C {devices/lab_pin.sym} 1140 1410 0 0 {name=l115_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1280 1410 0 0 {name=K3N2
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1300 1380 0 0 {name=l116_0 lab=K3m1}
C {devices/lab_pin.sym} 1260 1410 0 0 {name=l116_1 lab=r1b}
C {devices/lab_pin.sym} 1300 1440 0 0 {name=l116_2 lab=K3m2}
C {devices/lab_pin.sym} 1300 1410 0 0 {name=l116_3 lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 1440 1410 0 0 {name=K3N3
model=sg13_lv_nmos
w=1.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1460 1380 0 0 {name=l117_0 lab=K3m2}
C {devices/lab_pin.sym} 1420 1410 0 0 {name=l117_1 lab=r2b}
C {devices/lab_pin.sym} 1460 1440 0 0 {name=l117_2 lab=vss}
C {devices/lab_pin.sym} 1460 1410 0 0 {name=l117_3 lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1600 1410 0 0 {name=I43P
model=sg13_lv_pmos
w=4.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1620 1440 0 0 {name=l118_0 lab=p3}
C {devices/lab_pin.sym} 1580 1410 0 0 {name=l118_1 lab=p3n}
C {devices/lab_pin.sym} 1620 1380 0 0 {name=l118_2 lab=vdd}
C {devices/lab_pin.sym} 1620 1410 0 0 {name=l118_3 lab=vdd}
C {sg13g2_pr/sg13_lv_nmos.sym} 1760 1410 0 0 {name=I43N
model=sg13_lv_nmos
w=2.0u
l=0.13u
ng=1
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 1780 1380 0 0 {name=l119_0 lab=p3}
C {devices/lab_pin.sym} 1740 1410 0 0 {name=l119_1 lab=p3n}
C {devices/lab_pin.sym} 1780 1440 0 0 {name=l119_2 lab=vss}
C {devices/lab_pin.sym} 1780 1410 0 0 {name=l119_3 lab=vss}
C {sg13g2_pr/rppd.sym} 320 1520 0 0 {name=R
model=rppd
w=5e-07
l=0.00225
body=vss
b=0
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 320 1490 0 0 {name=l120_0 lab=y}
C {devices/lab_pin.sym} 320 1550 0 0 {name=l120_1 lab=x}
C {sg13g2_pr/cap_cmim.sym} 480 1520 0 0 {name=C
model=cap_cmim
w=2.8e-05
l=2.8e-05
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 480 1490 0 0 {name=l121_0 lab=x}
C {devices/lab_pin.sym} 480 1550 0 0 {name=l121_1 lab=vss}
C {sg13g2_pr/cap_cmim.sym} 640 1520 0 0 {name=CC
model=cap_cmim
w=2e-05
l=2e-05
m=1
spiceprefix=X}
C {devices/lab_pin.sym} 640 1490 0 0 {name=l122_0 lab=z}
C {devices/lab_pin.sym} 640 1550 0 0 {name=l122_1 lab=x}
