`timescale 1ns/1ps
// c432 : original ISCAS-85 circuit generated from c432.bench
module c432_orig (
    input  wire n1,
    input  wire n4,
    input  wire n8,
    input  wire n11,
    input  wire n14,
    input  wire n17,
    input  wire n21,
    input  wire n24,
    input  wire n27,
    input  wire n30,
    input  wire n34,
    input  wire n37,
    input  wire n40,
    input  wire n43,
    input  wire n47,
    input  wire n50,
    input  wire n53,
    input  wire n56,
    input  wire n60,
    input  wire n63,
    input  wire n66,
    input  wire n69,
    input  wire n73,
    input  wire n76,
    input  wire n79,
    input  wire n82,
    input  wire n86,
    input  wire n89,
    input  wire n92,
    input  wire n95,
    input  wire n99,
    input  wire n102,
    input  wire n105,
    input  wire n108,
    input  wire n112,
    input  wire n115,
    output wire n223,
    output wire n329,
    output wire n370,
    output wire n421,
    output wire n430,
    output wire n431,
    output wire n432
);
    wire n118;
    wire n119;
    wire n122;
    wire n123;
    wire n126;
    wire n127;
    wire n130;
    wire n131;
    wire n134;
    wire n135;
    wire n138;
    wire n139;
    wire n142;
    wire n143;
    wire n146;
    wire n147;
    wire n150;
    wire n151;
    wire n154;
    wire n157;
    wire n158;
    wire n159;
    wire n162;
    wire n165;
    wire n168;
    wire n171;
    wire n174;
    wire n177;
    wire n180;
    wire n183;
    wire n184;
    wire n185;
    wire n186;
    wire n187;
    wire n188;
    wire n189;
    wire n190;
    wire n191;
    wire n192;
    wire n193;
    wire n194;
    wire n195;
    wire n196;
    wire n197;
    wire n198;
    wire n199;
    wire n203;
    wire n213;
    wire n224;
    wire n227;
    wire n230;
    wire n233;
    wire n236;
    wire n239;
    wire n242;
    wire n243;
    wire n246;
    wire n247;
    wire n250;
    wire n251;
    wire n254;
    wire n255;
    wire n256;
    wire n257;
    wire n258;
    wire n259;
    wire n260;
    wire n263;
    wire n264;
    wire n267;
    wire n270;
    wire n273;
    wire n276;
    wire n279;
    wire n282;
    wire n285;
    wire n288;
    wire n289;
    wire n290;
    wire n291;
    wire n292;
    wire n293;
    wire n294;
    wire n295;
    wire n296;
    wire n300;
    wire n301;
    wire n302;
    wire n303;
    wire n304;
    wire n305;
    wire n306;
    wire n307;
    wire n308;
    wire n309;
    wire n319;
    wire n330;
    wire n331;
    wire n332;
    wire n333;
    wire n334;
    wire n335;
    wire n336;
    wire n337;
    wire n338;
    wire n339;
    wire n340;
    wire n341;
    wire n342;
    wire n343;
    wire n344;
    wire n345;
    wire n346;
    wire n347;
    wire n348;
    wire n349;
    wire n350;
    wire n351;
    wire n352;
    wire n353;
    wire n354;
    wire n355;
    wire n356;
    wire n357;
    wire n360;
    wire n371;
    wire n372;
    wire n373;
    wire n374;
    wire n375;
    wire n376;
    wire n377;
    wire n378;
    wire n379;
    wire n380;
    wire n381;
    wire n386;
    wire n393;
    wire n399;
    wire n404;
    wire n407;
    wire n411;
    wire n414;
    wire n415;
    wire n416;
    wire n417;
    wire n418;
    wire n419;
    wire n420;
    wire n422;
    wire n425;
    wire n428;
    wire n429;
    assign n118 = ~n1;
    assign n119 = ~n4;
    assign n122 = ~n11;
    assign n123 = ~n17;
    assign n126 = ~n24;
    assign n127 = ~n30;
    assign n130 = ~n37;
    assign n131 = ~n43;
    assign n134 = ~n50;
    assign n135 = ~n56;
    assign n138 = ~n63;
    assign n139 = ~n69;
    assign n142 = ~n76;
    assign n143 = ~n82;
    assign n146 = ~n89;
    assign n147 = ~n95;
    assign n150 = ~n102;
    assign n151 = ~n108;
    assign n154 = ~(n118 & n4);
    assign n157 = ~(n8 | n119);
    assign n158 = ~(n14 | n119);
    assign n159 = ~(n122 & n17);
    assign n162 = ~(n126 & n30);
    assign n165 = ~(n130 & n43);
    assign n168 = ~(n134 & n56);
    assign n171 = ~(n138 & n69);
    assign n174 = ~(n142 & n82);
    assign n177 = ~(n146 & n95);
    assign n180 = ~(n150 & n108);
    assign n183 = ~(n21 | n123);
    assign n184 = ~(n27 | n123);
    assign n185 = ~(n34 | n127);
    assign n186 = ~(n40 | n127);
    assign n187 = ~(n47 | n131);
    assign n188 = ~(n53 | n131);
    assign n189 = ~(n60 | n135);
    assign n190 = ~(n66 | n135);
    assign n191 = ~(n73 | n139);
    assign n192 = ~(n79 | n139);
    assign n193 = ~(n86 | n143);
    assign n194 = ~(n92 | n143);
    assign n195 = ~(n99 | n147);
    assign n196 = ~(n105 | n147);
    assign n197 = ~(n112 | n151);
    assign n198 = ~(n115 | n151);
    assign n199 = n154 & n159 & n162 & n165 & n168 & n171 & n174 & n177 & n180;
    assign n203 = ~n199;
    assign n213 = ~n199;
    assign n223 = ~n199;
    assign n224 = n203 ^ n154;
    assign n227 = n203 ^ n159;
    assign n230 = n203 ^ n162;
    assign n233 = n203 ^ n165;
    assign n236 = n203 ^ n168;
    assign n239 = n203 ^ n171;
    assign n242 = ~(n1 & n213);
    assign n243 = n203 ^ n174;
    assign n246 = ~(n213 & n11);
    assign n247 = n203 ^ n177;
    assign n250 = ~(n213 & n24);
    assign n251 = n203 ^ n180;
    assign n254 = ~(n213 & n37);
    assign n255 = ~(n213 & n50);
    assign n256 = ~(n213 & n63);
    assign n257 = ~(n213 & n76);
    assign n258 = ~(n213 & n89);
    assign n259 = ~(n213 & n102);
    assign n260 = ~(n224 & n157);
    assign n263 = ~(n224 & n158);
    assign n264 = ~(n227 & n183);
    assign n267 = ~(n230 & n185);
    assign n270 = ~(n233 & n187);
    assign n273 = ~(n236 & n189);
    assign n276 = ~(n239 & n191);
    assign n279 = ~(n243 & n193);
    assign n282 = ~(n247 & n195);
    assign n285 = ~(n251 & n197);
    assign n288 = ~(n227 & n184);
    assign n289 = ~(n230 & n186);
    assign n290 = ~(n233 & n188);
    assign n291 = ~(n236 & n190);
    assign n292 = ~(n239 & n192);
    assign n293 = ~(n243 & n194);
    assign n294 = ~(n247 & n196);
    assign n295 = ~(n251 & n198);
    assign n296 = n260 & n264 & n267 & n270 & n273 & n276 & n279 & n282 & n285;
    assign n300 = ~n263;
    assign n301 = ~n288;
    assign n302 = ~n289;
    assign n303 = ~n290;
    assign n304 = ~n291;
    assign n305 = ~n292;
    assign n306 = ~n293;
    assign n307 = ~n294;
    assign n308 = ~n295;
    assign n309 = ~n296;
    assign n319 = ~n296;
    assign n329 = ~n296;
    assign n330 = n309 ^ n260;
    assign n331 = n309 ^ n264;
    assign n332 = n309 ^ n267;
    assign n333 = n309 ^ n270;
    assign n334 = ~(n8 & n319);
    assign n335 = n309 ^ n273;
    assign n336 = ~(n319 & n21);
    assign n337 = n309 ^ n276;
    assign n338 = ~(n319 & n34);
    assign n339 = n309 ^ n279;
    assign n340 = ~(n319 & n47);
    assign n341 = n309 ^ n282;
    assign n342 = ~(n319 & n60);
    assign n343 = n309 ^ n285;
    assign n344 = ~(n319 & n73);
    assign n345 = ~(n319 & n86);
    assign n346 = ~(n319 & n99);
    assign n347 = ~(n319 & n112);
    assign n348 = ~(n330 & n300);
    assign n349 = ~(n331 & n301);
    assign n350 = ~(n332 & n302);
    assign n351 = ~(n333 & n303);
    assign n352 = ~(n335 & n304);
    assign n353 = ~(n337 & n305);
    assign n354 = ~(n339 & n306);
    assign n355 = ~(n341 & n307);
    assign n356 = ~(n343 & n308);
    assign n357 = n348 & n349 & n350 & n351 & n352 & n353 & n354 & n355 & n356;
    assign n360 = ~n357;
    assign n370 = ~n357;
    assign n371 = ~(n14 & n360);
    assign n372 = ~(n360 & n27);
    assign n373 = ~(n360 & n40);
    assign n374 = ~(n360 & n53);
    assign n375 = ~(n360 & n66);
    assign n376 = ~(n360 & n79);
    assign n377 = ~(n360 & n92);
    assign n378 = ~(n360 & n105);
    assign n379 = ~(n360 & n115);
    assign n380 = ~(n4 & n242 & n334 & n371);
    assign n381 = ~(n246 & n336 & n372 & n17);
    assign n386 = ~(n250 & n338 & n373 & n30);
    assign n393 = ~(n254 & n340 & n374 & n43);
    assign n399 = ~(n255 & n342 & n375 & n56);
    assign n404 = ~(n256 & n344 & n376 & n69);
    assign n407 = ~(n257 & n345 & n377 & n82);
    assign n411 = ~(n258 & n346 & n378 & n95);
    assign n414 = ~(n259 & n347 & n379 & n108);
    assign n415 = ~n380;
    assign n416 = n381 & n386 & n393 & n399 & n404 & n407 & n411 & n414;
    assign n417 = ~n393;
    assign n418 = ~n404;
    assign n419 = ~n407;
    assign n420 = ~n411;
    assign n421 = ~(n415 | n416);
    assign n422 = ~(n386 & n417);
    assign n425 = ~(n386 & n393 & n418 & n399);
    assign n428 = ~(n399 & n393 & n419);
    assign n429 = ~(n386 & n393 & n407 & n420);
    assign n430 = ~(n381 & n386 & n422 & n399);
    assign n431 = ~(n381 & n386 & n425 & n428);
    assign n432 = ~(n381 & n422 & n425 & n429);
endmodule
