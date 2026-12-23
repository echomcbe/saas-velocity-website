// How every creature sounds. Each line starts from the real animal's call and is then bent towards its size, class and temper.
// Layers are split by /. A layer: source, then f base Hz, d seconds of one call, n how many, g gap, s step per call or p pitch of each call (semitones), c pitch path inside a call, v mouth shapes,
// r roughness, b breath, l length of throat, t trill rate:depth, w wobble rate:depth, q ring or tooth rate, @ loudness, + start later. Sources: glot throat, syr bird whistle, hiss, strid scraping, click, knock, buzz wings, tone glass, bell, bub bubbles, drum chest, pluck, creak wood, grind stone.
export const BOOK = `
fire_01 glot f58 d1.5 c0,4,5,2,-4 v oh>ah>ah>oh r.7 b.25
fire_02 glot f420 d.42 c0,5,3 v oo>oh>oo r.05 b.1 n2 g.25 s-1
fire_03 syr f2300 d.9 c3,0,-2,-4 w9:1.6 h.35
fire_04 glot f95 d.7 c0,-2,1 v mm>oo r.3 l1.5 / knock f310 n3 g.18 @.6 +.6
fire_05 glot f230 d.22 c0,6,-2 v ah>eh n3 g.14 r.1 b.3
fire_06 glot f105 d.16 c2,0 v eh>oh n4 g.09 r.6 b.6 / hiss f900 d.25 @.5
fire_07 hiss f2600 d.7 c0,3,-2 t22:.4 / glot f340 d.2 v eh r.5 @.4 +.3
fire_08 strid f1400 q26 d.5 n2 g.12 / glot f150 v mm d.9 c0,2,0 @.5
fire_09 glot f330 d.2 c0,3,-3 v eh>ah n3 g.1 s-2 r.35
fire_10 hiss f1500 d.16 n2 g.2 / glot f72 d.8 c0,1,-2 v oh r.55 +.3
fire_11 click f900 q14 d.6 / strid f2600 q70 d.5 @.5
fire_12 glot f300 d.22 n5 g.13 s-1.2 c2,0,-2 v oo b.1 / click f2400 q30 d.25 @.5 +1.7
fire_L1 syr f900 d1.7 c0,7,4,9,7,0 w5.5:.5 h.5 / glot f225 d1.7 c0,7,4,9,7,0 v ah @.35
fire_L2 glot f70 d1.3 c0,3,2,-4 v oh>ah>oh r.8 / glot f330 d.7 c0,1,-1 v eh t9:.7 @.4 +.2 / hiss f4200 d.9 @.3 +.5
water_01 glot f130 d1.9 c0,7,5,-2 v oo>oh>oo w4:.4 b.1 l1.2
water_02 glot f520 d.8 c0,1,8,6 v ee>ah r.2 l.6 / syr f1800 d.6 c0,3,12,10 @.5 +.25
water_03 bub f380 n6 d.9 / glot f190 d.4 c0,5 v oo>ee @.55 +.3
water_04 knock f520 n4 g.12 / strid f1800 q40 d.4 @.6 +.45
water_05 glot f900 d.13 c0,7,3 v ee>eh n4 g.1 r.05
water_06 click f1700 q9 d.5 / glot f260 d.9 c0,5,7 v oo b.05 @.8 +.2
water_07 tone f180 d1.8 c0,5,12,7 / hiss f500 d1.6 @.3
water_08 glot f42 d1.4 c0,1,0,-2 v oh>ah r.9 l1.4 t19:.5
water_09 glot f92 d.8 c0,3,1 v mm>ah r.4 l1.2 / glot f80 d.17 n4 g.1 v oh r.6 +.95
water_10 glot f140 d.3 c0,2,-2 v oh n2 g.15 r.5 / click f900 q16 d.4 @.7 +.75
water_11 glot f700 d.18 c0,5,9 v oo>ee n2 g.18 / bub f900 n4 d.4 @.6
water_12 hiss f1200 d.35 c-5,8 / tone f420 d.4 c0,12 @.8
water_L1 glot f48 d2.6 c0,-1,-1,-6 v oo l2 r.05 w2:.15 / tone f192 d2.4 c0,-1,-1,-6 @.5
water_L2 glot f66 d2 c-3,5,9,2,-6 v oo>ah>ee>oh r.5 w6:.6 l1.3 / hiss f1800 d1.6 @.3
ice_01 glot f210 d.9 c-3,4,2,-4 v oo>ah>oo r.3 b.25
ice_02 glot f205 d.6 n2 g.12 s2 c-4,3,1 v eh>ah r.45 l.8 / glot f38 d1.3 v mm r.3 @.8
ice_03 glot f430 d.11 n7 g.05 v eh r.2 c0,1,-1 / glot f466 d.11 n7 g.05 v eh @.6
ice_04 glot f82 d1 c0,2,-3 v eh>ah>oh r.75 b.4 / hiss f700 d.2 n2 g.2 @.4
ice_05 click f3000 q12:60 d.8 / syr f1500 d.5 c0,4,9 @.6 +.6
ice_06 glot f1150 d.06 n9 g.035 v ee c2,-2 r.05
ice_07 glot f74 d.5 c0,1,-2 v mm>oh r.5 n2 g.2
ice_08 glot f290 d.3 n3 g.22 c0,1,-1 v oo r.04 b.12
ice_09 bell f310 d1.2 c0,-1 / glot f76 d.35 n3 g.12 v oh r.7 +.5
ice_10 glot f170 d.55 c-2,3,-3 v oh>ah>oh r.4 n2 g.08 s-2
ice_11 glot f88 d.75 n2 g.1 p0,-3 c-5,0,0,-3 v oh>ah r.5 l1.1
ice_12 tone f1250 d1 c0,7,12 / tone f1870 d.8 c0,5 @.5 +.2
ice_L1 tone f110 d2.4 c0,3,-2,5 / glot f55 d2.2 c0,3,-2,-5 v oo>ah>oo r.4 @.9 / syr f2600 d1.2 c12,0,-7 @.18 +.4
ice_L2 glot f120 d1.2 c-7,2,5,-6 v oo>ah>oo r.45 b.3 l1.1
earth_01 hiss f650 d.16 n3 g.09 / glot f250 d.5 c0,4,-3 v ee>eh r.5 @.8 +.65
earth_02 glot f52 d1.6 c-2,1,0,-3 v mm>oh r.25 l1.4 / knock f120 n1 @.5 +1.5
earth_03 hiss f1100 d.2 n3 g.14 c2,-2 / strid f3200 q48 d.4 @.5 +.6
earth_04 syr f1700 d.07 n7 g.05 c0,3 h.4 w30:.5
earth_05 glot f115 d1.4 c0,4,3,-2 v eh>ah>oh t11:.6 r.4
earth_06 glot f98 d.55 c0,-4 v oh>mm n2 g.4 r.35 b.3 l1.4
earth_07 glot f135 d.8 c0,3,1 v eh>ah t31:.7 r.75
earth_08 glot f380 d1 c-6,2,4,1 v eh>ah r.55 l.9 / glot f32 d1.3 v mm r.2 @.6
earth_09 syr f1900 d.18 c4,-5 h.6 / glot f310 d.6 c0,1,-1 v eh t13:.6 +.3
earth_10 strid f1100 q18 d.7 / tone f150 d.6 c0,-3 @.5
earth_11 glot f112 d.28 n4 g.16 p0,0,2,-1 c0,1,0 v oo r.05 l1.5
earth_12 glot f95 d.14 n3 g.13 c3,-3 v ah r.7 b.5 / knock f70 n2 g.15 +.75
earth_L1 knock f86 n3 g.34 @.9 / grind f180 d1.9 @1 / glot f40 d1.7 c0,-2,-2 v oh l2.2 r.5 @.8 +.5
earth_L2 glot f46 d2.6 c0,0,5,5,0 v oo>oh>oo l2 r.1 w3:.2 / glot f92 d2.4 c0,0,5,5,0 v oo @.35 +.1
leaf_01 glot f125 d1.7 c-6,2,3,2,-5 v oo>ah>oh r.35 b.15
leaf_02 glot f165 d1.8 c3,1,-4,-7 v ah>oh>mm r.2 b.3 l1.5
leaf_03 glot f88 d.9 v mm t40:.5 @.8 / hiss f3400 d.4 @.6 +.2
leaf_04 glot f105 d.35 n5 g.1 c-2,5,-2 v oo>oh>oo r.3 s1 l1.2
leaf_05 strid f2100 q85 d.16 n4 g.08
leaf_06 glot f60 d.9 n2 g.15 s-5 c0,1 v oo>oh l1.7 r.2
leaf_07 glot f480 d.13 n6 g.12 c2,-2 v oh>ah r.3
leaf_08 glot f620 d.35 n2 g.3 c0,4,1 v ee>oo r.02
leaf_09 glot f290 d.85 c1,0,-1 v eh>ah t17:.5 r.08
leaf_10 glot f760 d.07 n5 g.08 c0,-4 v ah r.3 / glot f620 d.5 c0,-5 v ah t24:.5 +.8
leaf_11 glot f360 d.4 n2 g.12 c0,3,-1 v oo>eh / knock f150 n1 +1.05
leaf_12 glot f58 d.55 n3 g.12 c0,3,-2 v ah>oh r.85 b.5 l1.6
leaf_L1 creak f90 d1.8 / glot f52 d2 c0,-3 v oh>oo l2 b.4 @.9
leaf_L2 glot f75 d1 c-4,6,-2 v oo>ah>mm r.65 / bub f220 n5 d.7 @.5 / click f700 q3 d.4 @.7 +.8
magic_01 glot f440 d.75 c-2,4,3,-4 v ee>ah>oo r.05
magic_02 glot f260 d.5 c0,2,-1 v mm>eh r.05 b.2 / tone f1040 d.9 c0,7 @.35
magic_03 glot f185 d.28 n3 g.14 c1,-2 v oh>ah r.7 / click f1300 q7 d.35 @.6 +1.2
magic_04 syr f1150 d.7 c0,6,9,3 h.3
magic_05 tone f330 d1.1 c0,3,6,9,12 / bub f500 n4 d.6 @.4
magic_06 buzz f125 d.9 c0,3,0 / strid f3000 q60 d.2 n2 g.1 @.5 +.3
magic_07 glot f520 d.1 n6 g.07 p0,-7,0,-7,0,-7 c0,-3 v eh r.25
magic_08 syr f3400 d.5 n2 g.2 c4,0,-6 h.1
magic_09 tone f520 d.35 n3 p0,5,9 g.05 / bub f700 n3 d.5 @.5
magic_10 glot f610 d1.5 v oo t17:.95 r.02
magic_11 glot f235 d.3 n3 p0,2,-1 g.16 v oh>eh r.4
magic_12 tone f260 d1 c0,8,2,10,4 w7:1
magic_L1 glot f98 d2.2 c0,7,12,7 v oo>ah>oh w5:.4 r.1 l1.4 / syr f1176 d2 c0,7,12,7 w5:.3 @.3 +.1
magic_L2 click f1900 q8 d1.6 @.6 / bell f147 d1.9 c0 / glot f49 d1.8 v oh l2 r.15 @.8
sky_01 syr f2700 d1 c0,3,0,-5 h.7 r.35
sky_02 syr f4200 d.035 n10 g.03 c5,-6 h.2 / buzz f210 d.6 @.5
sky_03 glot f620 d.5 n2 g.07 c-2,3,2 v eh>ah t28:.6 r.15
sky_04 syr f1400 d.28 c-5,9 h.15 / hiss f2500 d.4 @.5
sky_05 syr f1500 d.22 n5 p0,4,7,2,9 g.06 c6,-6 h.5
sky_06 buzz f74 d.7 c0,5,0 / strid f2800 q110 d.3 @.4 +.2
sky_07 glot f210 d.9 c-3,5,4 v oo>eh / click f1500 q24 d.5 @.7 +1
sky_08 glot f980 d.08 n5 g.16 c4,-4 v eh r.2
sky_09 glot f260 d.55 n2 g.08 p0,4 c4,7,2,-3 v ah>eh r.85 l.8 / click f1200 q12 d.4 @.6 +1.3
sky_10 glot f560 d.45 n2 g.1 c0,3,-4 v ah r.9
sky_11 click f3600 q22 d.3 n2 g.1 / syr f2600 d.12 n2 g.25 c0,4 @.6 +.1
sky_12 syr f3600 d.05 n12 g.025 p0,3,-2,5,1,-4,6,2,-1,4,0,7 h.25 w40:.6
sky_L1 glot f85 d1.1 c0,3,-4 v oh>ah r.7 / syr f1900 d.9 c5,3,-3 h.8 @.55 +.05
sky_L2 syr f640 d2 c0,5,3,8,0 w5:.5 h.2 b.3 / hiss f1300 d1.8 @.35 / glot f64 d1.8 v oo @.45
electric_01 drum f190 q11 d.8 / glot f150 d.2 n3 g.08 v oo c0,3 r.4 @.8 +.9
electric_02 buzz f95 d.9 c0,0,12 / click f2200 q40 d.4 @.6 +.6
electric_03 buzz f82 d.6 / click f1500 q5 d.5 @.9 +.35
electric_04 hiss f1600 d.09 n5 g.07 / glot f330 d.25 v oo @.6 +.9
electric_05 glot f520 d.06 n8 g.04 c2,-2 v eh>ee r.25
electric_06 buzz f232 d.32 n3 g.05 p0,5,2 c0,6,1 / click f2600 q18 d.3 @.4 +.9
electric_07 glot f128 d.32 n3 g.16 c2,-2 v mm>oo r.4
electric_08 tone f75 d1.3 c0,-4 / click f500 q10 d1 @.7
electric_09 syr f1250 d.9 t34:.9 h.5 / syr f1900 d.1 c0,6 +.98
electric_10 pluck f220 n4 p0,7,3,10 g.11 / strid f2400 q30 d.4 @.4 +.4
electric_11 glot f240 d.6 c0,2,-1 v oo>eh r.6 t26:.4
electric_12 knock f240 n1 / glot f180 d.6 c0,1,-2 v eh t8:.4 r.3 +.3
electric_L1 syr f1500 d1.4 c2,6,1,-6 h.9 r.3 / glot f50 d1.8 r.9 v oh @.8
electric_L2 glot f640 d1.4 c5,6,0,-6,-12 v ee>ah>oh t12:.5 r.3
fairy_01 glot f420 d.16 n3 g.1 p0,3,5 c0,2 v oo>oh / knock f110 n1 @.5 +.8
fairy_02 tone f880 d.3 n4 p0,4,7,12 g.02
fairy_03 buzz f138 d1.2 c0,2,-1,3,0 w3.2:.7
fairy_04 syr f3800 d.06 n14 g.02 p0,2,4,5,7,5,4,2,0,2,4,7,9,12 c3,-3 h.2
fairy_05 glot f1400 d.12 n2 g.2 c0,4,-2 v ee b.2
fairy_06 glot f235 d.95 c0,1,-1 v eh>ah t7.5:.5 r.1
fairy_07 glot f310 d1.5 c0,5,2,7,0 v oo>oh>oo w4.5:.5
fairy_08 buzz f240 d.4 @.7 / tone f1320 d.3 n2 p0,5 g.02 +.1
fairy_09 glot f380 d.4 n2 g.1 c0,-5,2 v oo / bub f600 n3 d.5 @.5
fairy_10 glot f350 d.6 c-3,2,1 v oo>ah r.12 l1.1 / hiss f2000 d.5 @.5 +.6
fairy_11 glot f640 d.05 n9 g.05 v mm r.3 b.7
fairy_12 tone f700 d.5 c0,9,4 w14:1.2 / bub f800 n3 d.3 @.6
fairy_L1 syr f1050 d1.5 c0,4,11,7,12 w6:.6 h.25 / glot f262 d1.4 v oo>ah c0,4,11,7,12 @.4
fairy_L2 glot f520 d1.5 c0,7,5,0,-3 v oo>ah>oo t9:.25 r.03 / tone f1040 d1.6 c0,7 @.4
dark_01 glot f330 d2 c-7,0,1,0,-1,-6 v oo>oh>oo r.04 b.08
dark_02 syr f4600 d.04 n9 g.04 c10,-12 h.4
dark_03 glot f400 d.35 n5 p7,4,2,-1,-4 g.16 c0,-1 v oo b.1
dark_04 syr f2500 d.14 n3 g.08 h.9 t60:.6 / buzz f66 d.7 @.5
dark_05 bell f660 d1.2 c0 / glot f56 d1 c0,-5 v mm>oh r.5 l1.6 +.3
dark_06 glot f310 d1.1 c-5,5,8,3 v oh>ah>ee r.95 b.3
dark_07 click f2600 q6 d.5 / hiss f1700 d.6 +.4 / glot f170 r.7 d.5 v eh @.4 +.45
dark_08 tone f98 d1.5 c0,1,-1 t5:.7 / hiss f380 d1.4 t5:.7 @.5
dark_09 glot f1700 d.07 n4 g.09 c0,5 v ee r.1
dark_10 knock f900 n5 g.08 / glot f600 d.2 n2 g.1 v ah>ee c2,-3 +.65
dark_11 glot f88 d.22 n5 g.2 c0,-2 v oh>ah r.85 b.6
dark_12 glot f240 d.7 n2 g.15 c-5,-4,9 v oo>ee r.15 / glot f700 d.06 n6 g.05 p0,2,1,3,0,-2 v ah r.2 +1.7
dark_L1 glot f44 d2.6 c0,2,0,-2,0 v oo>mm l2 r.3 / hiss f900 d2.6 t3:.5 @.6
dark_L2 glot f37 d2.4 c0,-2 v oh>oo l2.4 r.2 / glot f55.5 d2.3 c0,-2 v oh @.7 +.35 / bell f139 d2.4 c0 @.55 / hiss f260 d2.6 t1.6:.7 @.5
light_01 glot f76 d1.2 c-2,3,1,-5 v oh>ah>oh r.8 b.2 / glot f68 d.35 n2 g.18 v oh r.8 +1.35
light_02 tone f1560 d.2 n3 g.18 p0,0,4 / buzz f290 d.4 @.25
light_03 glot f620 d1.4 c-6,-5,3,6,5,-5 v oh>ah>eh>ah r.2
light_04 syr f3300 d.045 n11 g.03 p0,5,2,7,4,9,5,11,7,12,9 h.5
light_05 tone f392 d.8 n2 p0,7 g.02
light_06 glot f850 d.09 n4 g.1 c3,-3 v ah>eh r.3
light_07 tone f660 d.25 n5 p0,2,4,7,9 g.02
light_08 glot f1050 d.16 n3 g.09 c0,8,2 v ah>ee r.08
light_09 glot f760 d.08 n5 g.05 p0,2,4,2,5 c0,3 v eh>ee
light_10 tone f590 d.9 c0,4 t11:.4 / click f1300 q12 d.4 @.4
light_11 glot f155 d.6 c0,3,0 v mm>oh r.2 / hiss f1200 d.14 @.6 +.65
light_12 glot f340 d.8 c0,2,5,3 v mm r.03 b.1 / glot f300 d.3 c0,3 v mm @.7 +.95
light_L1 glot f262 d2 c0,4,7 v ah w5:.3 / glot f392 d1.9 c0,3,7 v ah @.6 +.1 / tone f1047 d1.8 c0,4,7 @.3
light_L2 glot f110 d1.5 c0,5,7,0 v oh>ah>oh w5:.3 r.2 / bell f880 d1.8 c0 @.5
poison_01 hiss f1100 d1.3 c0,2,-2 / glot f120 d1.1 r.8 v mm @.4
poison_02 strid f1500 q34 d.7 / click f800 q4 d.4 @.7 +.7
poison_03 syr f3000 d.9 t46:.95 h.15
poison_04 knock f160 n3 g.1 / glot f560 d.4 c0,5,-4 v eh r.35 +.4
poison_05 glot f260 d.7 c0,4,9,14 v oo>ee b.1 / bub f300 n3 d.4 @.5
poison_06 strid f900 q55 d.3 n3 g.08 / tone f240 d.9 c0,-3 @.6
poison_07 hiss f480 d1.7 c0,-3 / glot f46 d1.3 r.95 v mm @.7 +.2
poison_08 buzz f520 d.9 c0,3,-2,4
poison_09 glot f820 d.5 c0,-3 v oo t38:.8 / hiss f3000 d.4 @.3
poison_10 hiss f1500 d.6 t14:.6 / glot f130 d.4 v eh r.9 @.7 +.3
poison_11 strid f2300 q64 d.9 / hiss f3000 d.9 @.3
poison_12 tone f220 d1.6 c7,0,6,-3 / tone f233 d1.6 c7,0,6,-3 @.7
poison_L1 glot f62 d.7 c0,4,-3 v oh>ah r.7 / glot f92 d.6 c0,5,-3 v ah r.6 @.8 +.42 / glot f131 d.6 c0,3,-2 v eh r.6 @.7 +.84 / hiss f2400 d1.5 @.4 +.2
poison_L2 glot f105 d1.4 c3,8,2,-6 v eh>ah>oh r.85 / hiss f800 d1.5 t18:.5 @.6
final glot f33 d3 c0,5,3,7,-5 v oo>ah>oh r.6 l2.6 b.2 / glot f66 d2.8 c0,5,3,7,-5 v ah r.3 @.6 +.05 / bell f262 d3 c0 @.35 / tone f784 d2.6 c0,5,3,7,-5 @.2
fowl glot f500 d.1 n5 g.11 p0,1,0,2,5 c2,-3 v ah>eh r.35
hare glot f1100 d.3 c0,4,-3 v ee r.4 b.3
hog glot f120 d.2 n4 g.08 c1,-1 v eh>oh r.7 b.5
deer glot f240 d.5 c0,2,-3 v eh>oh r.3 b.3
duck glot f290 d.16 n4 g.12 s-1 c1,-2 v eh>ah r.6
goat glot f270 d.8 c0,1,-1 v eh>ah t8:.6 r.15
`;
// Shoulder-to-throat size used when the creature is not one of the 168
export const SIZES = { fowl: 0.5, hare: 0.45, hog: 1.1, deer: 1.6, duck: 0.5, goat: 1, final: 14, aeonyx: 14 };
// the lines above, read into parts
const num = (s) => +s, LET = { f: 'f', d: 'd', n: 'n', g: 'g', s: 's', r: 'r', b: 'b', l: 'l', h: 'h', '@': 'vol', '+': 'at' };
export const BOOKED = {}; for (const row of BOOK.trim().split('\n')) { const i = row.indexOf(' '), id = row.slice(0, i); BOOKED[id] = row.slice(i + 1).split(' / ').map((t) => { const T = t.trim().split(/\s+/), L = { src: T[0], f: 200, d: 0.5, n: 1, g: 0.1, s: 0, c: [0], v: ['ah'], r: 0, b: 0, l: 1, h: 0.3, vol: 1, at: 0 }; for (let k = 1; k < T.length; k++) { const q = T[k], a = q[0], rest = q.slice(1); if (a === 'c' || a === 'p') L[a] = rest.split(',').map(num); else if (a === 'v') L.v = (rest || T[++k]).split('>'); else if (a === 't' || a === 'w' || a === 'q') L[a] = rest.split(':').map(num); else if (LET[a]) L[LET[a]] = num(rest); } return L; }); }
BOOKED.aeonyx = BOOKED.final; // the first ring
