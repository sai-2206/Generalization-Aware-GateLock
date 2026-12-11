`timescale 1ns/1ps
// c880 : original ISCAS-85 circuit generated from c880.bench
module c880_orig (
    input  wire n1,
    input  wire n8,
    input  wire n13,
    input  wire n17,
    input  wire n26,
    input  wire n29,
    input  wire n36,
    input  wire n42,
    input  wire n51,
    input  wire n55,
    input  wire n59,
    input  wire n68,
    input  wire n72,
    input  wire n73,
    input  wire n74,
    input  wire n75,
    input  wire n80,
    input  wire n85,
    input  wire n86,
    input  wire n87,
    input  wire n88,
    input  wire n89,
    input  wire n90,
    input  wire n91,
    input  wire n96,
    input  wire n101,
    input  wire n106,
    input  wire n111,
    input  wire n116,
    input  wire n121,
    input  wire n126,
    input  wire n130,
    input  wire n135,
    input  wire n138,
    input  wire n143,
    input  wire n146,
    input  wire n149,
    input  wire n152,
    input  wire n153,
    input  wire n156,
    input  wire n159,
    input  wire n165,
    input  wire n171,
    input  wire n177,
    input  wire n183,
    input  wire n189,
    input  wire n195,
    input  wire n201,
    input  wire n207,
    input  wire n210,
    input  wire n219,
    input  wire n228,
    input  wire n237,
    input  wire n246,
    input  wire n255,
    input  wire n259,
    input  wire n260,
    input  wire n261,
    input  wire n267,
    input  wire n268,
    output wire n388,
    output wire n389,
    output wire n390,
    output wire n391,
    output wire n418,
    output wire n419,
    output wire n420,
    output wire n421,
    output wire n422,
    output wire n423,
    output wire n446,
    output wire n447,
    output wire n448,
    output wire n449,
    output wire n450,
    output wire n767,
    output wire n768,
    output wire n850,
    output wire n863,
    output wire n864,
    output wire n865,
    output wire n866,
    output wire n874,
    output wire n878,
    output wire n879,
    output wire n880
);
    wire n269;
    wire n270;
    wire n273;
    wire n276;
    wire n279;
    wire n280;
    wire n284;
    wire n285;
    wire n286;
    wire n287;
    wire n290;
    wire n291;
    wire n292;
    wire n293;
    wire n294;
    wire n295;
    wire n296;
    wire n297;
    wire n298;
    wire n301;
    wire n302;
    wire n303;
    wire n304;
    wire n305;
    wire n306;
    wire n307;
    wire n308;
    wire n309;
    wire n310;
    wire n316;
    wire n317;
    wire n318;
    wire n319;
    wire n322;
    wire n323;
    wire n324;
    wire n325;
    wire n326;
    wire n327;
    wire n328;
    wire n329;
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
    wire n363;
    wire n366;
    wire n369;
    wire n375;
    wire n376;
    wire n379;
    wire n382;
    wire n385;
    wire n392;
    wire n393;
    wire n399;
    wire n400;
    wire n401;
    wire n402;
    wire n403;
    wire n404;
    wire n405;
    wire n406;
    wire n407;
    wire n408;
    wire n409;
    wire n410;
    wire n411;
    wire n412;
    wire n413;
    wire n414;
    wire n415;
    wire n416;
    wire n417;
    wire n424;
    wire n425;
    wire n426;
    wire n427;
    wire n432;
    wire n437;
    wire n442;
    wire n443;
    wire n444;
    wire n445;
    wire n451;
    wire n460;
    wire n463;
    wire n466;
    wire n475;
    wire n476;
    wire n477;
    wire n478;
    wire n479;
    wire n480;
    wire n481;
    wire n482;
    wire n483;
    wire n488;
    wire n489;
    wire n490;
    wire n491;
    wire n492;
    wire n495;
    wire n498;
    wire n499;
    wire n500;
    wire n501;
    wire n502;
    wire n503;
    wire n504;
    wire n505;
    wire n506;
    wire n507;
    wire n508;
    wire n509;
    wire n510;
    wire n511;
    wire n512;
    wire n513;
    wire n514;
    wire n515;
    wire n516;
    wire n517;
    wire n518;
    wire n519;
    wire n520;
    wire n521;
    wire n522;
    wire n523;
    wire n524;
    wire n525;
    wire n526;
    wire n527;
    wire n528;
    wire n529;
    wire n530;
    wire n533;
    wire n536;
    wire n537;
    wire n538;
    wire n539;
    wire n540;
    wire n541;
    wire n542;
    wire n543;
    wire n544;
    wire n547;
    wire n550;
    wire n551;
    wire n552;
    wire n553;
    wire n557;
    wire n561;
    wire n565;
    wire n569;
    wire n573;
    wire n577;
    wire n581;
    wire n585;
    wire n586;
    wire n587;
    wire n588;
    wire n589;
    wire n590;
    wire n593;
    wire n596;
    wire n597;
    wire n600;
    wire n605;
    wire n606;
    wire n609;
    wire n615;
    wire n616;
    wire n619;
    wire n624;
    wire n625;
    wire n628;
    wire n631;
    wire n632;
    wire n635;
    wire n640;
    wire n641;
    wire n644;
    wire n650;
    wire n651;
    wire n654;
    wire n659;
    wire n660;
    wire n661;
    wire n662;
    wire n665;
    wire n669;
    wire n670;
    wire n673;
    wire n677;
    wire n678;
    wire n682;
    wire n686;
    wire n687;
    wire n692;
    wire n696;
    wire n697;
    wire n700;
    wire n704;
    wire n705;
    wire n708;
    wire n712;
    wire n713;
    wire n717;
    wire n721;
    wire n722;
    wire n727;
    wire n731;
    wire n732;
    wire n733;
    wire n734;
    wire n735;
    wire n736;
    wire n737;
    wire n738;
    wire n739;
    wire n740;
    wire n741;
    wire n742;
    wire n743;
    wire n744;
    wire n745;
    wire n746;
    wire n747;
    wire n748;
    wire n749;
    wire n750;
    wire n751;
    wire n752;
    wire n753;
    wire n754;
    wire n755;
    wire n756;
    wire n757;
    wire n758;
    wire n759;
    wire n760;
    wire n761;
    wire n762;
    wire n763;
    wire n764;
    wire n765;
    wire n766;
    wire n769;
    wire n770;
    wire n771;
    wire n772;
    wire n773;
    wire n777;
    wire n778;
    wire n781;
    wire n782;
    wire n785;
    wire n786;
    wire n787;
    wire n788;
    wire n789;
    wire n790;
    wire n791;
    wire n792;
    wire n793;
    wire n794;
    wire n795;
    wire n796;
    wire n802;
    wire n803;
    wire n804;
    wire n805;
    wire n806;
    wire n807;
    wire n808;
    wire n809;
    wire n810;
    wire n811;
    wire n812;
    wire n813;
    wire n814;
    wire n815;
    wire n819;
    wire n822;
    wire n825;
    wire n826;
    wire n827;
    wire n828;
    wire n829;
    wire n830;
    wire n831;
    wire n832;
    wire n833;
    wire n834;
    wire n835;
    wire n836;
    wire n837;
    wire n838;
    wire n839;
    wire n840;
    wire n841;
    wire n842;
    wire n843;
    wire n844;
    wire n845;
    wire n846;
    wire n847;
    wire n848;
    wire n849;
    wire n851;
    wire n852;
    wire n853;
    wire n854;
    wire n855;
    wire n856;
    wire n857;
    wire n858;
    wire n859;
    wire n860;
    wire n861;
    wire n862;
    wire n867;
    wire n868;
    wire n869;
    wire n870;
    wire n871;
    wire n872;
    wire n873;
    wire n875;
    wire n876;
    wire n877;
    assign n269 = ~(n1 & n8 & n13 & n17);
    assign n270 = ~(n1 & n26 & n13 & n17);
    assign n273 = n29 & n36 & n42;
    assign n276 = n1 & n26 & n51;
    assign n279 = ~(n1 & n8 & n51 & n17);
    assign n280 = ~(n1 & n8 & n13 & n55);
    assign n284 = ~(n59 & n42 & n68 & n72);
    assign n285 = ~(n29 & n68);
    assign n286 = ~(n59 & n68 & n74);
    assign n287 = n29 & n75 & n80;
    assign n290 = n29 & n75 & n42;
    assign n291 = n29 & n36 & n80;
    assign n292 = n29 & n36 & n42;
    assign n293 = n59 & n75 & n80;
    assign n294 = n59 & n75 & n42;
    assign n295 = n59 & n36 & n80;
    assign n296 = n59 & n36 & n42;
    assign n297 = n85 & n86;
    assign n298 = n87 | n88;
    assign n301 = ~(n91 & n96);
    assign n302 = n91 | n96;
    assign n303 = ~(n101 & n106);
    assign n304 = n101 | n106;
    assign n305 = ~(n111 & n116);
    assign n306 = n111 | n116;
    assign n307 = ~(n121 & n126);
    assign n308 = n121 | n126;
    assign n309 = n8 & n138;
    assign n310 = ~n268;
    assign n316 = n51 & n138;
    assign n317 = n17 & n138;
    assign n318 = n152 & n138;
    assign n319 = ~(n59 & n156);
    assign n322 = ~(n17 | n42);
    assign n323 = n17 & n42;
    assign n324 = ~(n159 & n165);
    assign n325 = n159 | n165;
    assign n326 = ~(n171 & n177);
    assign n327 = n171 | n177;
    assign n328 = ~(n183 & n189);
    assign n329 = n183 | n189;
    assign n330 = ~(n195 & n201);
    assign n331 = n195 | n201;
    assign n332 = n210 & n91;
    assign n333 = n210 & n96;
    assign n334 = n210 & n101;
    assign n335 = n210 & n106;
    assign n336 = n210 & n111;
    assign n337 = n255 & n259;
    assign n338 = n210 & n116;
    assign n339 = n255 & n260;
    assign n340 = n210 & n121;
    assign n341 = n255 & n267;
    assign n342 = ~n269;
    assign n343 = ~n273;
    assign n344 = n270 | n273;
    assign n345 = ~n276;
    assign n346 = ~n276;
    assign n347 = ~n279;
    assign n348 = ~(n280 | n284);
    assign n349 = n280 | n285;
    assign n350 = n280 | n286;
    assign n351 = ~n293;
    assign n352 = ~n294;
    assign n353 = ~n295;
    assign n354 = ~n296;
    assign n355 = ~(n89 & n298);
    assign n356 = n90 & n298;
    assign n357 = ~(n301 & n302);
    assign n360 = ~(n303 & n304);
    assign n363 = ~(n305 & n306);
    assign n366 = ~(n307 & n308);
    assign n369 = ~n310;
    assign n375 = ~(n322 | n323);
    assign n376 = ~(n324 & n325);
    assign n379 = ~(n326 & n327);
    assign n382 = ~(n328 & n329);
    assign n385 = ~(n330 & n331);
    assign n388 = n290;
    assign n389 = n291;
    assign n390 = n292;
    assign n391 = n297;
    assign n392 = n270 | n343;
    assign n393 = ~n345;
    assign n399 = ~n346;
    assign n400 = n348 & n73;
    assign n401 = ~n349;
    assign n402 = ~n350;
    assign n403 = ~n355;
    assign n404 = ~n357;
    assign n405 = ~n360;
    assign n406 = n357 & n360;
    assign n407 = ~n363;
    assign n408 = ~n366;
    assign n409 = n363 & n366;
    assign n410 = ~(n347 & n352);
    assign n411 = ~n376;
    assign n412 = ~n379;
    assign n413 = n376 & n379;
    assign n414 = ~n382;
    assign n415 = ~n385;
    assign n416 = n382 & n385;
    assign n417 = n210 & n369;
    assign n418 = n342;
    assign n419 = n344;
    assign n420 = n351;
    assign n421 = n353;
    assign n422 = n354;
    assign n423 = n356;
    assign n424 = ~n400;
    assign n425 = n404 & n405;
    assign n426 = n407 & n408;
    assign n427 = n319 & n393 & n55;
    assign n432 = n393 & n17 & n287;
    assign n437 = ~(n393 & n287 & n55);
    assign n442 = ~(n375 & n59 & n156 & n393);
    assign n443 = ~(n393 & n319 & n17);
    assign n444 = n411 & n412;
    assign n445 = n414 & n415;
    assign n446 = n392;
    assign n447 = n399;
    assign n448 = n401;
    assign n449 = n402;
    assign n450 = n403;
    assign n451 = ~n424;
    assign n460 = ~(n406 | n425);
    assign n463 = ~(n409 | n426);
    assign n466 = ~(n442 & n410);
    assign n475 = n143 & n427;
    assign n476 = n310 & n432;
    assign n477 = n146 & n427;
    assign n478 = n310 & n432;
    assign n479 = n149 & n427;
    assign n480 = n310 & n432;
    assign n481 = n153 & n427;
    assign n482 = n310 & n432;
    assign n483 = ~(n443 & n1);
    assign n488 = n369 | n437;
    assign n489 = n369 | n437;
    assign n490 = n369 | n437;
    assign n491 = n369 | n437;
    assign n492 = ~(n413 | n444);
    assign n495 = ~(n416 | n445);
    assign n498 = ~(n130 & n460);
    assign n499 = n130 | n460;
    assign n500 = ~(n463 & n135);
    assign n501 = n463 | n135;
    assign n502 = n91 & n466;
    assign n503 = ~(n475 | n476);
    assign n504 = n96 & n466;
    assign n505 = ~(n477 | n478);
    assign n506 = n101 & n466;
    assign n507 = ~(n479 | n480);
    assign n508 = n106 & n466;
    assign n509 = ~(n481 | n482);
    assign n510 = n143 & n483;
    assign n511 = n111 & n466;
    assign n512 = n146 & n483;
    assign n513 = n116 & n466;
    assign n514 = n149 & n483;
    assign n515 = n121 & n466;
    assign n516 = n153 & n483;
    assign n517 = n126 & n466;
    assign n518 = ~(n130 & n492);
    assign n519 = n130 | n492;
    assign n520 = ~(n495 & n207);
    assign n521 = n495 | n207;
    assign n522 = n451 & n159;
    assign n523 = n451 & n165;
    assign n524 = n451 & n171;
    assign n525 = n451 & n177;
    assign n526 = n451 & n183;
    assign n527 = ~(n451 & n189);
    assign n528 = ~(n451 & n195);
    assign n529 = ~(n451 & n201);
    assign n530 = ~(n498 & n499);
    assign n533 = ~(n500 & n501);
    assign n536 = ~(n309 | n502);
    assign n537 = ~(n316 | n504);
    assign n538 = ~(n317 | n506);
    assign n539 = ~(n318 | n508);
    assign n540 = ~(n510 | n511);
    assign n541 = ~(n512 | n513);
    assign n542 = ~(n514 | n515);
    assign n543 = ~(n516 | n517);
    assign n544 = ~(n518 & n519);
    assign n547 = ~(n520 & n521);
    assign n550 = ~n530;
    assign n551 = ~n533;
    assign n552 = n530 & n533;
    assign n553 = ~(n536 & n503);
    assign n557 = ~(n537 & n505);
    assign n561 = ~(n538 & n507);
    assign n565 = ~(n539 & n509);
    assign n569 = ~(n488 & n540);
    assign n573 = ~(n489 & n541);
    assign n577 = ~(n490 & n542);
    assign n581 = ~(n491 & n543);
    assign n585 = ~n544;
    assign n586 = ~n547;
    assign n587 = n544 & n547;
    assign n588 = n550 & n551;
    assign n589 = n585 & n586;
    assign n590 = ~(n553 & n159);
    assign n593 = n553 | n159;
    assign n596 = n246 & n553;
    assign n597 = ~(n557 & n165);
    assign n600 = n557 | n165;
    assign n605 = n246 & n557;
    assign n606 = ~(n561 & n171);
    assign n609 = n561 | n171;
    assign n615 = n246 & n561;
    assign n616 = ~(n565 & n177);
    assign n619 = n565 | n177;
    assign n624 = n246 & n565;
    assign n625 = ~(n569 & n183);
    assign n628 = n569 | n183;
    assign n631 = n246 & n569;
    assign n632 = ~(n573 & n189);
    assign n635 = n573 | n189;
    assign n640 = n246 & n573;
    assign n641 = ~(n577 & n195);
    assign n644 = n577 | n195;
    assign n650 = n246 & n577;
    assign n651 = ~(n581 & n201);
    assign n654 = n581 | n201;
    assign n659 = n246 & n581;
    assign n660 = ~(n552 | n588);
    assign n661 = ~(n587 | n589);
    assign n662 = ~n590;
    assign n665 = n593 & n590;
    assign n669 = ~(n596 | n522);
    assign n670 = ~n597;
    assign n673 = n600 & n597;
    assign n677 = ~(n605 | n523);
    assign n678 = ~n606;
    assign n682 = n609 & n606;
    assign n686 = ~(n615 | n524);
    assign n687 = ~n616;
    assign n692 = n619 & n616;
    assign n696 = ~(n624 | n525);
    assign n697 = ~n625;
    assign n700 = n628 & n625;
    assign n704 = ~(n631 | n526);
    assign n705 = ~n632;
    assign n708 = n635 & n632;
    assign n712 = ~(n337 | n640);
    assign n713 = ~n641;
    assign n717 = n644 & n641;
    assign n721 = ~(n339 | n650);
    assign n722 = ~n651;
    assign n727 = n654 & n651;
    assign n731 = ~(n341 | n659);
    assign n732 = ~(n654 & n261);
    assign n733 = ~(n644 & n654 & n261);
    assign n734 = ~(n635 & n644 & n654 & n261);
    assign n735 = ~n662;
    assign n736 = n228 & n665;
    assign n737 = n237 & n662;
    assign n738 = ~n670;
    assign n739 = n228 & n673;
    assign n740 = n237 & n670;
    assign n741 = ~n678;
    assign n742 = n228 & n682;
    assign n743 = n237 & n678;
    assign n744 = ~n687;
    assign n745 = n228 & n692;
    assign n746 = n237 & n687;
    assign n747 = ~n697;
    assign n748 = n228 & n700;
    assign n749 = n237 & n697;
    assign n750 = ~n705;
    assign n751 = n228 & n708;
    assign n752 = n237 & n705;
    assign n753 = ~n713;
    assign n754 = n228 & n717;
    assign n755 = n237 & n713;
    assign n756 = ~n722;
    assign n757 = ~(n727 | n261);
    assign n758 = n727 & n261;
    assign n759 = n228 & n727;
    assign n760 = n237 & n722;
    assign n761 = ~(n644 & n722);
    assign n762 = ~(n635 & n713);
    assign n763 = ~(n635 & n644 & n722);
    assign n764 = ~(n609 & n687);
    assign n765 = ~(n600 & n678);
    assign n766 = ~(n600 & n609 & n687);
    assign n767 = n660;
    assign n768 = n661;
    assign n769 = ~(n736 | n737);
    assign n770 = ~(n739 | n740);
    assign n771 = ~(n742 | n743);
    assign n772 = ~(n745 | n746);
    assign n773 = ~(n750 & n762 & n763 & n734);
    assign n777 = ~(n748 | n749);
    assign n778 = ~(n753 & n761 & n733);
    assign n781 = ~(n751 | n752);
    assign n782 = ~(n756 & n732);
    assign n785 = ~(n754 | n755);
    assign n786 = ~(n757 | n758);
    assign n787 = ~(n759 | n760);
    assign n788 = ~(n700 | n773);
    assign n789 = n700 & n773;
    assign n790 = ~(n708 | n778);
    assign n791 = n708 & n778;
    assign n792 = ~(n717 | n782);
    assign n793 = n717 & n782;
    assign n794 = n219 & n786;
    assign n795 = ~(n628 & n773);
    assign n796 = ~(n795 & n747);
    assign n802 = ~(n788 | n789);
    assign n803 = ~(n790 | n791);
    assign n804 = ~(n792 | n793);
    assign n805 = ~(n340 | n794);
    assign n806 = ~(n692 | n796);
    assign n807 = n692 & n796;
    assign n808 = n219 & n802;
    assign n809 = n219 & n803;
    assign n810 = n219 & n804;
    assign n811 = ~(n805 & n787 & n731 & n529);
    assign n812 = ~(n619 & n796);
    assign n813 = ~(n609 & n619 & n796);
    assign n814 = ~(n600 & n609 & n619 & n796);
    assign n815 = ~(n738 & n765 & n766 & n814);
    assign n819 = ~(n741 & n764 & n813);
    assign n822 = ~(n744 & n812);
    assign n825 = ~(n806 | n807);
    assign n826 = ~(n335 | n808);
    assign n827 = ~(n336 | n809);
    assign n828 = ~(n338 | n810);
    assign n829 = ~n811;
    assign n830 = ~(n665 | n815);
    assign n831 = n665 & n815;
    assign n832 = ~(n673 | n819);
    assign n833 = n673 & n819;
    assign n834 = ~(n682 | n822);
    assign n835 = n682 & n822;
    assign n836 = n219 & n825;
    assign n837 = ~(n826 & n777 & n704);
    assign n838 = ~(n827 & n781 & n712 & n527);
    assign n839 = ~(n828 & n785 & n721 & n528);
    assign n840 = ~n829;
    assign n841 = ~(n815 & n593);
    assign n842 = ~(n830 | n831);
    assign n843 = ~(n832 | n833);
    assign n844 = ~(n834 | n835);
    assign n845 = ~(n334 | n836);
    assign n846 = ~n837;
    assign n847 = ~n838;
    assign n848 = ~n839;
    assign n849 = n735 & n841;
    assign n850 = n840;
    assign n851 = n219 & n842;
    assign n852 = n219 & n843;
    assign n853 = n219 & n844;
    assign n854 = ~(n845 & n772 & n696);
    assign n855 = ~n846;
    assign n856 = ~n847;
    assign n857 = ~n848;
    assign n858 = ~n849;
    assign n859 = ~(n417 | n851);
    assign n860 = ~(n332 | n852);
    assign n861 = ~(n333 | n853);
    assign n862 = ~n854;
    assign n863 = n855;
    assign n864 = n856;
    assign n865 = n857;
    assign n866 = n858;
    assign n867 = ~(n859 & n769 & n669);
    assign n868 = ~(n860 & n770 & n677);
    assign n869 = ~(n861 & n771 & n686);
    assign n870 = ~n862;
    assign n871 = ~n867;
    assign n872 = ~n868;
    assign n873 = ~n869;
    assign n874 = n870;
    assign n875 = ~n871;
    assign n876 = ~n872;
    assign n877 = ~n873;
    assign n878 = n875;
    assign n879 = n876;
    assign n880 = n877;
endmodule
