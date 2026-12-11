module lift_original(input wire [73727:0] data_i, output wire [14335:0] data_o);
wire [2047:0] v_118;
assign v_118 = ~data_i[0 +: 2048];
wire [2047:0] v_119;
assign v_119 = ~data_i[2048 +: 2048];
wire [2047:0] v_122;
assign v_122 = ~data_i[6144 +: 2048];
wire [2047:0] v_123;
assign v_123 = ~data_i[10240 +: 2048];
wire [2047:0] v_126;
assign v_126 = ~data_i[14336 +: 2048];
wire [2047:0] v_127;
assign v_127 = ~data_i[18432 +: 2048];
wire [2047:0] v_130;
assign v_130 = ~data_i[22528 +: 2048];
wire [2047:0] v_131;
assign v_131 = ~data_i[26624 +: 2048];
wire [2047:0] v_134;
assign v_134 = ~data_i[30720 +: 2048];
wire [2047:0] v_135;
assign v_135 = ~data_i[34816 +: 2048];
wire [2047:0] v_138;
assign v_138 = ~data_i[38912 +: 2048];
wire [2047:0] v_139;
assign v_139 = ~data_i[43008 +: 2048];
wire [2047:0] v_142;
assign v_142 = ~data_i[47104 +: 2048];
wire [2047:0] v_143;
assign v_143 = ~data_i[51200 +: 2048];
wire [2047:0] v_146;
assign v_146 = ~data_i[55296 +: 2048];
wire [2047:0] v_147;
assign v_147 = ~data_i[59392 +: 2048];
wire [2047:0] v_150;
assign v_150 = ~data_i[63488 +: 2048];
wire [2047:0] v_151;
assign v_151 = ~data_i[67584 +: 2048];
wire [2047:0] v_154;
assign v_154 = ~(v_118 & data_i[2048 +: 2048]);
wire [2047:0] v_157;
assign v_157 = ~(data_i[4096 +: 2048] | v_119);
wire [2047:0] v_158;
assign v_158 = ~(data_i[8192 +: 2048] | v_119);
wire [2047:0] v_159;
assign v_159 = ~(v_122 & data_i[10240 +: 2048]);
wire [2047:0] v_183;
assign v_183 = ~(data_i[12288 +: 2048] | v_123);
wire [2047:0] v_184;
assign v_184 = ~(data_i[16384 +: 2048] | v_123);
wire [2047:0] v_162;
assign v_162 = ~(v_126 & data_i[18432 +: 2048]);
wire [2047:0] v_185;
assign v_185 = ~(data_i[20480 +: 2048] | v_127);
wire [2047:0] v_186;
assign v_186 = ~(data_i[24576 +: 2048] | v_127);
wire [2047:0] v_165;
assign v_165 = ~(v_130 & data_i[26624 +: 2048]);
wire [2047:0] v_187;
assign v_187 = ~(data_i[28672 +: 2048] | v_131);
wire [2047:0] v_188;
assign v_188 = ~(data_i[32768 +: 2048] | v_131);
wire [2047:0] v_168;
assign v_168 = ~(v_134 & data_i[34816 +: 2048]);
wire [2047:0] v_189;
assign v_189 = ~(data_i[36864 +: 2048] | v_135);
wire [2047:0] v_190;
assign v_190 = ~(data_i[40960 +: 2048] | v_135);
wire [2047:0] v_171;
assign v_171 = ~(v_138 & data_i[43008 +: 2048]);
wire [2047:0] v_191;
assign v_191 = ~(data_i[45056 +: 2048] | v_139);
wire [2047:0] v_192;
assign v_192 = ~(data_i[49152 +: 2048] | v_139);
wire [2047:0] v_174;
assign v_174 = ~(v_142 & data_i[51200 +: 2048]);
wire [2047:0] v_193;
assign v_193 = ~(data_i[53248 +: 2048] | v_143);
wire [2047:0] v_194;
assign v_194 = ~(data_i[57344 +: 2048] | v_143);
wire [2047:0] v_177;
assign v_177 = ~(v_146 & data_i[59392 +: 2048]);
wire [2047:0] v_195;
assign v_195 = ~(data_i[61440 +: 2048] | v_147);
wire [2047:0] v_196;
assign v_196 = ~(data_i[65536 +: 2048] | v_147);
wire [2047:0] v_180;
assign v_180 = ~(v_150 & data_i[67584 +: 2048]);
wire [2047:0] v_197;
assign v_197 = ~(data_i[69632 +: 2048] | v_151);
wire [2047:0] v_198;
assign v_198 = ~(data_i[71680 +: 2048] | v_151);
wire [2047:0] v_199;
assign v_199 = (v_154 & v_159 & v_162 & v_165 & v_168 & v_171 & v_174 & v_177 & v_180);
wire [2047:0] v_203;
assign v_203 = ~v_199;
wire [2047:0] v_213;
assign v_213 = ~v_199;
wire [2047:0] v_223;
assign v_223 = ~v_199;
wire [2047:0] v_224;
assign v_224 = (v_203 ^ v_154);
wire [2047:0] v_227;
assign v_227 = (v_203 ^ v_159);
wire [2047:0] v_230;
assign v_230 = (v_203 ^ v_162);
wire [2047:0] v_233;
assign v_233 = (v_203 ^ v_165);
wire [2047:0] v_236;
assign v_236 = (v_203 ^ v_168);
wire [2047:0] v_239;
assign v_239 = (v_203 ^ v_171);
wire [2047:0] v_243;
assign v_243 = (v_203 ^ v_174);
wire [2047:0] v_247;
assign v_247 = (v_203 ^ v_177);
wire [2047:0] v_251;
assign v_251 = (v_203 ^ v_180);
wire [2047:0] v_242;
assign v_242 = ~(data_i[0 +: 2048] & v_213);
wire [2047:0] v_246;
assign v_246 = ~(v_213 & data_i[6144 +: 2048]);
wire [2047:0] v_250;
assign v_250 = ~(v_213 & data_i[14336 +: 2048]);
wire [2047:0] v_254;
assign v_254 = ~(v_213 & data_i[22528 +: 2048]);
wire [2047:0] v_255;
assign v_255 = ~(v_213 & data_i[30720 +: 2048]);
wire [2047:0] v_256;
assign v_256 = ~(v_213 & data_i[38912 +: 2048]);
wire [2047:0] v_257;
assign v_257 = ~(v_213 & data_i[47104 +: 2048]);
wire [2047:0] v_258;
assign v_258 = ~(v_213 & data_i[55296 +: 2048]);
wire [2047:0] v_259;
assign v_259 = ~(v_213 & data_i[63488 +: 2048]);
wire [2047:0] v_260;
assign v_260 = ~(v_224 & v_157);
wire [2047:0] v_263;
assign v_263 = ~(v_224 & v_158);
wire [2047:0] v_264;
assign v_264 = ~(v_227 & v_183);
wire [2047:0] v_288;
assign v_288 = ~(v_227 & v_184);
wire [2047:0] v_267;
assign v_267 = ~(v_230 & v_185);
wire [2047:0] v_289;
assign v_289 = ~(v_230 & v_186);
wire [2047:0] v_270;
assign v_270 = ~(v_233 & v_187);
wire [2047:0] v_290;
assign v_290 = ~(v_233 & v_188);
wire [2047:0] v_273;
assign v_273 = ~(v_236 & v_189);
wire [2047:0] v_291;
assign v_291 = ~(v_236 & v_190);
wire [2047:0] v_276;
assign v_276 = ~(v_239 & v_191);
wire [2047:0] v_292;
assign v_292 = ~(v_239 & v_192);
wire [2047:0] v_279;
assign v_279 = ~(v_243 & v_193);
wire [2047:0] v_293;
assign v_293 = ~(v_243 & v_194);
wire [2047:0] v_282;
assign v_282 = ~(v_247 & v_195);
wire [2047:0] v_294;
assign v_294 = ~(v_247 & v_196);
wire [2047:0] v_285;
assign v_285 = ~(v_251 & v_197);
wire [2047:0] v_295;
assign v_295 = ~(v_251 & v_198);
wire [2047:0] v_300;
assign v_300 = ~v_263;
wire [2047:0] v_301;
assign v_301 = ~v_288;
wire [2047:0] v_302;
assign v_302 = ~v_289;
wire [2047:0] v_303;
assign v_303 = ~v_290;
wire [2047:0] v_304;
assign v_304 = ~v_291;
wire [2047:0] v_305;
assign v_305 = ~v_292;
wire [2047:0] v_306;
assign v_306 = ~v_293;
wire [2047:0] v_307;
assign v_307 = ~v_294;
wire [2047:0] v_296;
assign v_296 = (v_260 & v_264 & v_267 & v_270 & v_273 & v_276 & v_279 & v_282 & v_285);
wire [2047:0] v_308;
assign v_308 = ~v_295;
wire [2047:0] v_309;
assign v_309 = ~v_296;
wire [2047:0] v_319;
assign v_319 = ~v_296;
wire [2047:0] v_329;
assign v_329 = ~v_296;
wire [2047:0] v_330;
assign v_330 = (v_309 ^ v_260);
wire [2047:0] v_331;
assign v_331 = (v_309 ^ v_264);
wire [2047:0] v_332;
assign v_332 = (v_309 ^ v_267);
wire [2047:0] v_333;
assign v_333 = (v_309 ^ v_270);
wire [2047:0] v_335;
assign v_335 = (v_309 ^ v_273);
wire [2047:0] v_337;
assign v_337 = (v_309 ^ v_276);
wire [2047:0] v_339;
assign v_339 = (v_309 ^ v_279);
wire [2047:0] v_341;
assign v_341 = (v_309 ^ v_282);
wire [2047:0] v_343;
assign v_343 = (v_309 ^ v_285);
wire [2047:0] v_334;
assign v_334 = ~(data_i[4096 +: 2048] & v_319);
wire [2047:0] v_336;
assign v_336 = ~(v_319 & data_i[12288 +: 2048]);
wire [2047:0] v_338;
assign v_338 = ~(v_319 & data_i[20480 +: 2048]);
wire [2047:0] v_340;
assign v_340 = ~(v_319 & data_i[28672 +: 2048]);
wire [2047:0] v_342;
assign v_342 = ~(v_319 & data_i[36864 +: 2048]);
wire [2047:0] v_344;
assign v_344 = ~(v_319 & data_i[45056 +: 2048]);
wire [2047:0] v_345;
assign v_345 = ~(v_319 & data_i[53248 +: 2048]);
wire [2047:0] v_346;
assign v_346 = ~(v_319 & data_i[61440 +: 2048]);
wire [2047:0] v_347;
assign v_347 = ~(v_319 & data_i[69632 +: 2048]);
wire [2047:0] v_348;
assign v_348 = ~(v_330 & v_300);
wire [2047:0] v_349;
assign v_349 = ~(v_331 & v_301);
wire [2047:0] v_350;
assign v_350 = ~(v_332 & v_302);
wire [2047:0] v_351;
assign v_351 = ~(v_333 & v_303);
wire [2047:0] v_352;
assign v_352 = ~(v_335 & v_304);
wire [2047:0] v_353;
assign v_353 = ~(v_337 & v_305);
wire [2047:0] v_354;
assign v_354 = ~(v_339 & v_306);
wire [2047:0] v_355;
assign v_355 = ~(v_341 & v_307);
wire [2047:0] v_356;
assign v_356 = ~(v_343 & v_308);
wire [2047:0] v_357;
assign v_357 = (v_348 & v_349 & v_350 & v_351 & v_352 & v_353 & v_354 & v_355 & v_356);
wire [2047:0] v_360;
assign v_360 = ~v_357;
wire [2047:0] v_370;
assign v_370 = ~v_357;
wire [2047:0] v_371;
assign v_371 = ~(data_i[8192 +: 2048] & v_360);
wire [2047:0] v_372;
assign v_372 = ~(v_360 & data_i[16384 +: 2048]);
wire [2047:0] v_373;
assign v_373 = ~(v_360 & data_i[24576 +: 2048]);
wire [2047:0] v_374;
assign v_374 = ~(v_360 & data_i[32768 +: 2048]);
wire [2047:0] v_375;
assign v_375 = ~(v_360 & data_i[40960 +: 2048]);
wire [2047:0] v_376;
assign v_376 = ~(v_360 & data_i[49152 +: 2048]);
wire [2047:0] v_377;
assign v_377 = ~(v_360 & data_i[57344 +: 2048]);
wire [2047:0] v_378;
assign v_378 = ~(v_360 & data_i[65536 +: 2048]);
wire [2047:0] v_379;
assign v_379 = ~(v_360 & data_i[71680 +: 2048]);
wire [2047:0] v_380;
assign v_380 = ~(data_i[2048 +: 2048] & v_242 & v_334 & v_371);
wire [2047:0] v_381;
assign v_381 = ~(v_246 & v_336 & v_372 & data_i[10240 +: 2048]);
wire [2047:0] v_386;
assign v_386 = ~(v_250 & v_338 & v_373 & data_i[18432 +: 2048]);
wire [2047:0] v_393;
assign v_393 = ~(v_254 & v_340 & v_374 & data_i[26624 +: 2048]);
wire [2047:0] v_399;
assign v_399 = ~(v_255 & v_342 & v_375 & data_i[34816 +: 2048]);
wire [2047:0] v_404;
assign v_404 = ~(v_256 & v_344 & v_376 & data_i[43008 +: 2048]);
wire [2047:0] v_407;
assign v_407 = ~(v_257 & v_345 & v_377 & data_i[51200 +: 2048]);
wire [2047:0] v_411;
assign v_411 = ~(v_258 & v_346 & v_378 & data_i[59392 +: 2048]);
wire [2047:0] v_414;
assign v_414 = ~(v_259 & v_347 & v_379 & data_i[67584 +: 2048]);
wire [2047:0] v_415;
assign v_415 = ~v_380;
wire [2047:0] v_417;
assign v_417 = ~v_393;
wire [2047:0] v_418;
assign v_418 = ~v_404;
wire [2047:0] v_419;
assign v_419 = ~v_407;
wire [2047:0] v_420;
assign v_420 = ~v_411;
wire [2047:0] v_416;
assign v_416 = (v_381 & v_386 & v_393 & v_399 & v_404 & v_407 & v_411 & v_414);
wire [2047:0] v_422;
assign v_422 = ~(v_386 & v_417);
wire [2047:0] v_425;
assign v_425 = ~(v_386 & v_393 & v_418 & v_399);
wire [2047:0] v_428;
assign v_428 = ~(v_399 & v_393 & v_419);
wire [2047:0] v_429;
assign v_429 = ~(v_386 & v_393 & v_407 & v_420);
wire [2047:0] v_421;
assign v_421 = ~(v_415 | v_416);
wire [2047:0] v_430;
assign v_430 = ~(v_381 & v_386 & v_422 & v_399);
wire [2047:0] v_431;
assign v_431 = ~(v_381 & v_386 & v_425 & v_428);
wire [2047:0] v_432;
assign v_432 = ~(v_381 & v_422 & v_425 & v_429);
assign data_o[0 +: 2048] = v_223;
assign data_o[2048 +: 2048] = v_329;
assign data_o[4096 +: 2048] = v_370;
assign data_o[6144 +: 2048] = v_421;
assign data_o[8192 +: 2048] = v_430;
assign data_o[10240 +: 2048] = v_431;
assign data_o[12288 +: 2048] = v_432;
endmodule
module lift_locked(input wire [73727:0] data_i, output wire [14335:0] data_o, input wire [63:0] fixed_i, input wire [127:0] init_i, input wire use_fixed);
wire [2047:0] v_118;
assign v_118 = ~data_i[0 +: 2048];
wire [2047:0] v_119;
assign v_119 = ~data_i[2048 +: 2048];
wire [2047:0] v_122;
assign v_122 = ~data_i[6144 +: 2048];
wire [2047:0] v_123;
assign v_123 = ~data_i[10240 +: 2048];
wire [2047:0] v_126;
assign v_126 = ~data_i[14336 +: 2048];
wire [2047:0] v_127;
assign v_127 = ~data_i[18432 +: 2048];
wire [2047:0] v_130;
assign v_130 = ~data_i[22528 +: 2048];
wire [2047:0] v_131;
assign v_131 = ~data_i[26624 +: 2048];
wire [2047:0] v_134;
assign v_134 = ~data_i[30720 +: 2048];
wire [2047:0] v_135;
assign v_135 = ~data_i[34816 +: 2048];
wire [2047:0] v_138;
assign v_138 = ~data_i[38912 +: 2048];
wire [2047:0] v_139;
assign v_139 = ~data_i[43008 +: 2048];
wire [2047:0] v_142;
assign v_142 = ~data_i[47104 +: 2048];
wire [2047:0] v_143;
assign v_143 = ~data_i[51200 +: 2048];
wire [2047:0] v_146;
assign v_146 = ~data_i[55296 +: 2048];
wire [2047:0] v_147;
assign v_147 = ~data_i[59392 +: 2048];
wire [2047:0] v_150;
assign v_150 = ~data_i[63488 +: 2048];
wire [2047:0] v_151;
assign v_151 = ~data_i[67584 +: 2048];
wire [2047:0] v_154;
assign v_154 = ~(v_118 & data_i[2048 +: 2048]);
wire [2047:0] v_157;
wire [2047:0] k1_12 = use_fixed ? {2048{fixed_i[24]}} : ((data_i[4096 +: 2048] & {2048{init_i[51]}}) | (~data_i[4096 +: 2048] & {2048{init_i[49]}}));
wire [2047:0] k2_12 = use_fixed ? {2048{fixed_i[25]}} : ((data_i[4096 +: 2048] & {2048{init_i[50]}}) | (~data_i[4096 +: 2048] & {2048{init_i[48]}}));
assign v_157 = (~k1_12 & data_i[4096 +: 2048]) |
                (~k1_12 & ~v_119) |
                (k2_12 & ~data_i[4096 +: 2048] & v_119);
wire [2047:0] v_158;
wire [2047:0] k1_21 = use_fixed ? {2048{fixed_i[42]}} : ((data_i[8192 +: 2048] & {2048{init_i[87]}}) | (~data_i[8192 +: 2048] & {2048{init_i[85]}}));
wire [2047:0] k2_21 = use_fixed ? {2048{fixed_i[43]}} : ((data_i[8192 +: 2048] & {2048{init_i[86]}}) | (~data_i[8192 +: 2048] & {2048{init_i[84]}}));
assign v_158 = (~k1_21 & data_i[8192 +: 2048]) |
                (~k1_21 & ~v_119) |
                (k2_21 & ~data_i[8192 +: 2048] & v_119);
wire [2047:0] v_159;
assign v_159 = ~(v_122 & data_i[10240 +: 2048]);
wire [2047:0] v_183;
wire [2047:0] k1_2 = use_fixed ? {2048{fixed_i[4]}} : ((data_i[12288 +: 2048] & {2048{init_i[11]}}) | (~data_i[12288 +: 2048] & {2048{init_i[9]}}));
wire [2047:0] k2_2 = use_fixed ? {2048{fixed_i[5]}} : ((data_i[12288 +: 2048] & {2048{init_i[10]}}) | (~data_i[12288 +: 2048] & {2048{init_i[8]}}));
assign v_183 = (~k1_2 & data_i[12288 +: 2048]) |
                (~k1_2 & ~v_123) |
                (k2_2 & ~data_i[12288 +: 2048] & v_123);
wire [2047:0] v_184;
assign v_184 = ~(data_i[16384 +: 2048] | v_123);
wire [2047:0] v_162;
assign v_162 = ~(v_126 & data_i[18432 +: 2048]);
wire [2047:0] v_185;
assign v_185 = ~(data_i[20480 +: 2048] | v_127);
wire [2047:0] v_186;
assign v_186 = ~(data_i[24576 +: 2048] | v_127);
wire [2047:0] v_165;
wire [2047:0] k1_5 = use_fixed ? {2048{fixed_i[10]}} : ((v_130 & {2048{init_i[23]}}) | (~v_130 & {2048{init_i[21]}}));
wire [2047:0] k2_5 = use_fixed ? {2048{fixed_i[11]}} : ((v_130 & {2048{init_i[22]}}) | (~v_130 & {2048{init_i[20]}}));
assign v_165 = (~k1_5 & ~v_130) |
                (~k1_5 & data_i[26624 +: 2048])  |
                (k2_5 & v_130 & ~data_i[26624 +: 2048]);
wire [2047:0] v_187;
assign v_187 = ~(data_i[28672 +: 2048] | v_131);
wire [2047:0] v_188;
assign v_188 = ~(data_i[32768 +: 2048] | v_131);
wire [2047:0] v_168;
assign v_168 = ~(v_134 & data_i[34816 +: 2048]);
wire [2047:0] v_189;
assign v_189 = ~(data_i[36864 +: 2048] | v_135);
wire [2047:0] v_190;
wire [2047:0] k1_4 = use_fixed ? {2048{fixed_i[8]}} : ((data_i[40960 +: 2048] & {2048{init_i[19]}}) | (~data_i[40960 +: 2048] & {2048{init_i[17]}}));
wire [2047:0] k2_4 = use_fixed ? {2048{fixed_i[9]}} : ((data_i[40960 +: 2048] & {2048{init_i[18]}}) | (~data_i[40960 +: 2048] & {2048{init_i[16]}}));
assign v_190 = (~k1_4 & data_i[40960 +: 2048]) |
                (~k1_4 & ~v_135) |
                (k2_4 & ~data_i[40960 +: 2048] & v_135);
wire [2047:0] v_171;
assign v_171 = ~(v_138 & data_i[43008 +: 2048]);
wire [2047:0] v_191;
wire [2047:0] k1_10 = use_fixed ? {2048{fixed_i[20]}} : ((data_i[45056 +: 2048] & {2048{init_i[43]}}) | (~data_i[45056 +: 2048] & {2048{init_i[41]}}));
wire [2047:0] k2_10 = use_fixed ? {2048{fixed_i[21]}} : ((data_i[45056 +: 2048] & {2048{init_i[42]}}) | (~data_i[45056 +: 2048] & {2048{init_i[40]}}));
assign v_191 = (~k1_10 & data_i[45056 +: 2048]) |
                (~k1_10 & ~v_139) |
                (k2_10 & ~data_i[45056 +: 2048] & v_139);
wire [2047:0] v_192;
assign v_192 = ~(data_i[49152 +: 2048] | v_139);
wire [2047:0] v_174;
wire [2047:0] k1_20 = use_fixed ? {2048{fixed_i[40]}} : ((v_142 & {2048{init_i[83]}}) | (~v_142 & {2048{init_i[81]}}));
wire [2047:0] k2_20 = use_fixed ? {2048{fixed_i[41]}} : ((v_142 & {2048{init_i[82]}}) | (~v_142 & {2048{init_i[80]}}));
assign v_174 = (~k1_20 & ~v_142) |
                (~k1_20 & data_i[51200 +: 2048])  |
                (k2_20 & v_142 & ~data_i[51200 +: 2048]);
wire [2047:0] v_193;
wire [2047:0] k1_31 = use_fixed ? {2048{fixed_i[62]}} : ((data_i[53248 +: 2048] & {2048{init_i[127]}}) | (~data_i[53248 +: 2048] & {2048{init_i[125]}}));
wire [2047:0] k2_31 = use_fixed ? {2048{fixed_i[63]}} : ((data_i[53248 +: 2048] & {2048{init_i[126]}}) | (~data_i[53248 +: 2048] & {2048{init_i[124]}}));
assign v_193 = (~k1_31 & data_i[53248 +: 2048]) |
                (~k1_31 & ~v_143) |
                (k2_31 & ~data_i[53248 +: 2048] & v_143);
wire [2047:0] v_194;
wire [2047:0] k1_11 = use_fixed ? {2048{fixed_i[22]}} : ((data_i[57344 +: 2048] & {2048{init_i[47]}}) | (~data_i[57344 +: 2048] & {2048{init_i[45]}}));
wire [2047:0] k2_11 = use_fixed ? {2048{fixed_i[23]}} : ((data_i[57344 +: 2048] & {2048{init_i[46]}}) | (~data_i[57344 +: 2048] & {2048{init_i[44]}}));
assign v_194 = (~k1_11 & data_i[57344 +: 2048]) |
                (~k1_11 & ~v_143) |
                (k2_11 & ~data_i[57344 +: 2048] & v_143);
wire [2047:0] v_177;
wire [2047:0] k1_1 = use_fixed ? {2048{fixed_i[2]}} : ((v_146 & {2048{init_i[7]}}) | (~v_146 & {2048{init_i[5]}}));
wire [2047:0] k2_1 = use_fixed ? {2048{fixed_i[3]}} : ((v_146 & {2048{init_i[6]}}) | (~v_146 & {2048{init_i[4]}}));
assign v_177 = (~k1_1 & ~v_146) |
                (~k1_1 & data_i[59392 +: 2048])  |
                (k2_1 & v_146 & ~data_i[59392 +: 2048]);
wire [2047:0] v_195;
assign v_195 = ~(data_i[61440 +: 2048] | v_147);
wire [2047:0] v_196;
assign v_196 = ~(data_i[65536 +: 2048] | v_147);
wire [2047:0] v_180;
assign v_180 = ~(v_150 & data_i[67584 +: 2048]);
wire [2047:0] v_197;
assign v_197 = ~(data_i[69632 +: 2048] | v_151);
wire [2047:0] v_198;
assign v_198 = ~(data_i[71680 +: 2048] | v_151);
wire [2047:0] v_199;
assign v_199 = (v_154 & v_159 & v_162 & v_165 & v_168 & v_171 & v_174 & v_177 & v_180);
wire [2047:0] v_203;
assign v_203 = ~v_199;
wire [2047:0] v_213;
assign v_213 = ~v_199;
wire [2047:0] v_223;
assign v_223 = ~v_199;
wire [2047:0] v_224;
assign v_224 = (v_203 ^ v_154);
wire [2047:0] v_227;
assign v_227 = (v_203 ^ v_159);
wire [2047:0] v_230;
wire [2047:0] k1_22 = use_fixed ? {2048{fixed_i[44]}} : ((v_203 & {2048{init_i[91]}}) | (~v_203 & {2048{init_i[89]}}));
wire [2047:0] k2_22 = use_fixed ? {2048{fixed_i[45]}} : ((v_203 & {2048{init_i[90]}}) | (~v_203 & {2048{init_i[88]}}));
assign v_230 = (~k1_22 & v_162) |
                ( k2_22 & ~v_162) |
                ( k1_22 & ~v_203 & ~v_162);
wire [2047:0] v_233;
assign v_233 = (v_203 ^ v_165);
wire [2047:0] v_236;
wire [2047:0] k1_13 = use_fixed ? {2048{fixed_i[26]}} : ((v_203 & {2048{init_i[55]}}) | (~v_203 & {2048{init_i[53]}}));
wire [2047:0] k2_13 = use_fixed ? {2048{fixed_i[27]}} : ((v_203 & {2048{init_i[54]}}) | (~v_203 & {2048{init_i[52]}}));
assign v_236 = (~k1_13 & v_168) |
                ( k2_13 & ~v_168) |
                ( k1_13 & ~v_203 & ~v_168);
wire [2047:0] v_239;
assign v_239 = (v_203 ^ v_171);
wire [2047:0] v_243;
assign v_243 = (v_203 ^ v_174);
wire [2047:0] v_247;
wire [2047:0] k1_30 = use_fixed ? {2048{fixed_i[60]}} : ((v_203 & {2048{init_i[123]}}) | (~v_203 & {2048{init_i[121]}}));
wire [2047:0] k2_30 = use_fixed ? {2048{fixed_i[61]}} : ((v_203 & {2048{init_i[122]}}) | (~v_203 & {2048{init_i[120]}}));
assign v_247 = (~k1_30 & v_177) |
                ( k2_30 & ~v_177) |
                ( k1_30 & ~v_203 & ~v_177);
wire [2047:0] v_251;
assign v_251 = (v_203 ^ v_180);
wire [2047:0] v_242;
assign v_242 = ~(data_i[0 +: 2048] & v_213);
wire [2047:0] v_246;
assign v_246 = ~(v_213 & data_i[6144 +: 2048]);
wire [2047:0] v_250;
wire [2047:0] k1_17 = use_fixed ? {2048{fixed_i[34]}} : ((v_213 & {2048{init_i[71]}}) | (~v_213 & {2048{init_i[69]}}));
wire [2047:0] k2_17 = use_fixed ? {2048{fixed_i[35]}} : ((v_213 & {2048{init_i[70]}}) | (~v_213 & {2048{init_i[68]}}));
assign v_250 = (~k1_17 & ~v_213) |
                (~k1_17 & data_i[14336 +: 2048])  |
                (k2_17 & v_213 & ~data_i[14336 +: 2048]);
wire [2047:0] v_254;
wire [2047:0] k1_26 = use_fixed ? {2048{fixed_i[52]}} : ((v_213 & {2048{init_i[107]}}) | (~v_213 & {2048{init_i[105]}}));
wire [2047:0] k2_26 = use_fixed ? {2048{fixed_i[53]}} : ((v_213 & {2048{init_i[106]}}) | (~v_213 & {2048{init_i[104]}}));
assign v_254 = (~k1_26 & ~v_213) |
                (~k1_26 & data_i[22528 +: 2048])  |
                (k2_26 & v_213 & ~data_i[22528 +: 2048]);
wire [2047:0] v_255;
wire [2047:0] k1_27 = use_fixed ? {2048{fixed_i[54]}} : ((v_213 & {2048{init_i[111]}}) | (~v_213 & {2048{init_i[109]}}));
wire [2047:0] k2_27 = use_fixed ? {2048{fixed_i[55]}} : ((v_213 & {2048{init_i[110]}}) | (~v_213 & {2048{init_i[108]}}));
assign v_255 = (~k1_27 & ~v_213) |
                (~k1_27 & data_i[30720 +: 2048])  |
                (k2_27 & v_213 & ~data_i[30720 +: 2048]);
wire [2047:0] v_256;
assign v_256 = ~(v_213 & data_i[38912 +: 2048]);
wire [2047:0] v_257;
assign v_257 = ~(v_213 & data_i[47104 +: 2048]);
wire [2047:0] v_258;
assign v_258 = ~(v_213 & data_i[55296 +: 2048]);
wire [2047:0] v_259;
wire [2047:0] k1_7 = use_fixed ? {2048{fixed_i[14]}} : ((v_213 & {2048{init_i[31]}}) | (~v_213 & {2048{init_i[29]}}));
wire [2047:0] k2_7 = use_fixed ? {2048{fixed_i[15]}} : ((v_213 & {2048{init_i[30]}}) | (~v_213 & {2048{init_i[28]}}));
assign v_259 = (~k1_7 & ~v_213) |
                (~k1_7 & data_i[63488 +: 2048])  |
                (k2_7 & v_213 & ~data_i[63488 +: 2048]);
wire [2047:0] v_260;
assign v_260 = ~(v_224 & v_157);
wire [2047:0] v_263;
assign v_263 = ~(v_224 & v_158);
wire [2047:0] v_264;
assign v_264 = ~(v_227 & v_183);
wire [2047:0] v_288;
wire [2047:0] k1_15 = use_fixed ? {2048{fixed_i[30]}} : ((v_227 & {2048{init_i[63]}}) | (~v_227 & {2048{init_i[61]}}));
wire [2047:0] k2_15 = use_fixed ? {2048{fixed_i[31]}} : ((v_227 & {2048{init_i[62]}}) | (~v_227 & {2048{init_i[60]}}));
assign v_288 = (~k1_15 & ~v_227) |
                (~k1_15 & v_184)  |
                (k2_15 & v_227 & ~v_184);
wire [2047:0] v_267;
assign v_267 = ~(v_230 & v_185);
wire [2047:0] v_289;
assign v_289 = ~(v_230 & v_186);
wire [2047:0] v_270;
assign v_270 = ~(v_233 & v_187);
wire [2047:0] v_290;
wire [2047:0] k1_29 = use_fixed ? {2048{fixed_i[58]}} : ((v_233 & {2048{init_i[119]}}) | (~v_233 & {2048{init_i[117]}}));
wire [2047:0] k2_29 = use_fixed ? {2048{fixed_i[59]}} : ((v_233 & {2048{init_i[118]}}) | (~v_233 & {2048{init_i[116]}}));
assign v_290 = (~k1_29 & ~v_233) |
                (~k1_29 & v_188)  |
                (k2_29 & v_233 & ~v_188);
wire [2047:0] v_273;
assign v_273 = ~(v_236 & v_189);
wire [2047:0] v_291;
assign v_291 = ~(v_236 & v_190);
wire [2047:0] v_276;
assign v_276 = ~(v_239 & v_191);
wire [2047:0] v_292;
wire [2047:0] k1_0 = use_fixed ? {2048{fixed_i[0]}} : ((v_239 & {2048{init_i[3]}}) | (~v_239 & {2048{init_i[1]}}));
wire [2047:0] k2_0 = use_fixed ? {2048{fixed_i[1]}} : ((v_239 & {2048{init_i[2]}}) | (~v_239 & {2048{init_i[0]}}));
assign v_292 = (~k1_0 & ~v_239) |
                (~k1_0 & v_192)  |
                (k2_0 & v_239 & ~v_192);
wire [2047:0] v_279;
assign v_279 = ~(v_243 & v_193);
wire [2047:0] v_293;
assign v_293 = ~(v_243 & v_194);
wire [2047:0] v_282;
wire [2047:0] k1_9 = use_fixed ? {2048{fixed_i[18]}} : ((v_247 & {2048{init_i[39]}}) | (~v_247 & {2048{init_i[37]}}));
wire [2047:0] k2_9 = use_fixed ? {2048{fixed_i[19]}} : ((v_247 & {2048{init_i[38]}}) | (~v_247 & {2048{init_i[36]}}));
assign v_282 = (~k1_9 & ~v_247) |
                (~k1_9 & v_195)  |
                (k2_9 & v_247 & ~v_195);
wire [2047:0] v_294;
assign v_294 = ~(v_247 & v_196);
wire [2047:0] v_285;
assign v_285 = ~(v_251 & v_197);
wire [2047:0] v_295;
assign v_295 = ~(v_251 & v_198);
wire [2047:0] v_300;
assign v_300 = ~v_263;
wire [2047:0] v_301;
assign v_301 = ~v_288;
wire [2047:0] v_302;
assign v_302 = ~v_289;
wire [2047:0] v_303;
assign v_303 = ~v_290;
wire [2047:0] v_304;
assign v_304 = ~v_291;
wire [2047:0] v_305;
assign v_305 = ~v_292;
wire [2047:0] v_306;
assign v_306 = ~v_293;
wire [2047:0] v_307;
assign v_307 = ~v_294;
wire [2047:0] v_296;
assign v_296 = (v_260 & v_264 & v_267 & v_270 & v_273 & v_276 & v_279 & v_282 & v_285);
wire [2047:0] v_308;
assign v_308 = ~v_295;
wire [2047:0] v_309;
assign v_309 = ~v_296;
wire [2047:0] v_319;
assign v_319 = ~v_296;
wire [2047:0] v_329;
assign v_329 = ~v_296;
wire [2047:0] v_330;
assign v_330 = (v_309 ^ v_260);
wire [2047:0] v_331;
assign v_331 = (v_309 ^ v_264);
wire [2047:0] v_332;
assign v_332 = (v_309 ^ v_267);
wire [2047:0] v_333;
wire [2047:0] k1_24 = use_fixed ? {2048{fixed_i[48]}} : ((v_309 & {2048{init_i[99]}}) | (~v_309 & {2048{init_i[97]}}));
wire [2047:0] k2_24 = use_fixed ? {2048{fixed_i[49]}} : ((v_309 & {2048{init_i[98]}}) | (~v_309 & {2048{init_i[96]}}));
assign v_333 = (~k1_24 & v_270) |
                ( k2_24 & ~v_270) |
                ( k1_24 & ~v_309 & ~v_270);
wire [2047:0] v_335;
assign v_335 = (v_309 ^ v_273);
wire [2047:0] v_337;
wire [2047:0] k1_23 = use_fixed ? {2048{fixed_i[46]}} : ((v_309 & {2048{init_i[95]}}) | (~v_309 & {2048{init_i[93]}}));
wire [2047:0] k2_23 = use_fixed ? {2048{fixed_i[47]}} : ((v_309 & {2048{init_i[94]}}) | (~v_309 & {2048{init_i[92]}}));
assign v_337 = (~k1_23 & v_276) |
                ( k2_23 & ~v_276) |
                ( k1_23 & ~v_309 & ~v_276);
wire [2047:0] v_339;
wire [2047:0] k1_14 = use_fixed ? {2048{fixed_i[28]}} : ((v_309 & {2048{init_i[59]}}) | (~v_309 & {2048{init_i[57]}}));
wire [2047:0] k2_14 = use_fixed ? {2048{fixed_i[29]}} : ((v_309 & {2048{init_i[58]}}) | (~v_309 & {2048{init_i[56]}}));
assign v_339 = (~k1_14 & v_279) |
                ( k2_14 & ~v_279) |
                ( k1_14 & ~v_309 & ~v_279);
wire [2047:0] v_341;
assign v_341 = (v_309 ^ v_282);
wire [2047:0] v_343;
wire [2047:0] k1_8 = use_fixed ? {2048{fixed_i[16]}} : ((v_309 & {2048{init_i[35]}}) | (~v_309 & {2048{init_i[33]}}));
wire [2047:0] k2_8 = use_fixed ? {2048{fixed_i[17]}} : ((v_309 & {2048{init_i[34]}}) | (~v_309 & {2048{init_i[32]}}));
assign v_343 = (~k1_8 & v_285) |
                ( k2_8 & ~v_285) |
                ( k1_8 & ~v_309 & ~v_285);
wire [2047:0] v_334;
assign v_334 = ~(data_i[4096 +: 2048] & v_319);
wire [2047:0] v_336;
assign v_336 = ~(v_319 & data_i[12288 +: 2048]);
wire [2047:0] v_338;
assign v_338 = ~(v_319 & data_i[20480 +: 2048]);
wire [2047:0] v_340;
assign v_340 = ~(v_319 & data_i[28672 +: 2048]);
wire [2047:0] v_342;
assign v_342 = ~(v_319 & data_i[36864 +: 2048]);
wire [2047:0] v_344;
wire [2047:0] k1_28 = use_fixed ? {2048{fixed_i[56]}} : ((v_319 & {2048{init_i[115]}}) | (~v_319 & {2048{init_i[113]}}));
wire [2047:0] k2_28 = use_fixed ? {2048{fixed_i[57]}} : ((v_319 & {2048{init_i[114]}}) | (~v_319 & {2048{init_i[112]}}));
assign v_344 = (~k1_28 & ~v_319) |
                (~k1_28 & data_i[45056 +: 2048])  |
                (k2_28 & v_319 & ~data_i[45056 +: 2048]);
wire [2047:0] v_345;
assign v_345 = ~(v_319 & data_i[53248 +: 2048]);
wire [2047:0] v_346;
assign v_346 = ~(v_319 & data_i[61440 +: 2048]);
wire [2047:0] v_347;
assign v_347 = ~(v_319 & data_i[69632 +: 2048]);
wire [2047:0] v_348;
assign v_348 = ~(v_330 & v_300);
wire [2047:0] v_349;
wire [2047:0] k1_25 = use_fixed ? {2048{fixed_i[50]}} : ((v_331 & {2048{init_i[103]}}) | (~v_331 & {2048{init_i[101]}}));
wire [2047:0] k2_25 = use_fixed ? {2048{fixed_i[51]}} : ((v_331 & {2048{init_i[102]}}) | (~v_331 & {2048{init_i[100]}}));
assign v_349 = (~k1_25 & ~v_331) |
                (~k1_25 & v_301)  |
                (k2_25 & v_331 & ~v_301);
wire [2047:0] v_350;
assign v_350 = ~(v_332 & v_302);
wire [2047:0] v_351;
assign v_351 = ~(v_333 & v_303);
wire [2047:0] v_352;
wire [2047:0] k1_6 = use_fixed ? {2048{fixed_i[12]}} : ((v_335 & {2048{init_i[27]}}) | (~v_335 & {2048{init_i[25]}}));
wire [2047:0] k2_6 = use_fixed ? {2048{fixed_i[13]}} : ((v_335 & {2048{init_i[26]}}) | (~v_335 & {2048{init_i[24]}}));
assign v_352 = (~k1_6 & ~v_335) |
                (~k1_6 & v_304)  |
                (k2_6 & v_335 & ~v_304);
wire [2047:0] v_353;
wire [2047:0] k1_3 = use_fixed ? {2048{fixed_i[6]}} : ((v_337 & {2048{init_i[15]}}) | (~v_337 & {2048{init_i[13]}}));
wire [2047:0] k2_3 = use_fixed ? {2048{fixed_i[7]}} : ((v_337 & {2048{init_i[14]}}) | (~v_337 & {2048{init_i[12]}}));
assign v_353 = (~k1_3 & ~v_337) |
                (~k1_3 & v_305)  |
                (k2_3 & v_337 & ~v_305);
wire [2047:0] v_354;
assign v_354 = ~(v_339 & v_306);
wire [2047:0] v_355;
assign v_355 = ~(v_341 & v_307);
wire [2047:0] v_356;
assign v_356 = ~(v_343 & v_308);
wire [2047:0] v_357;
assign v_357 = (v_348 & v_349 & v_350 & v_351 & v_352 & v_353 & v_354 & v_355 & v_356);
wire [2047:0] v_360;
assign v_360 = ~v_357;
wire [2047:0] v_370;
assign v_370 = ~v_357;
wire [2047:0] v_371;
assign v_371 = ~(data_i[8192 +: 2048] & v_360);
wire [2047:0] v_372;
assign v_372 = ~(v_360 & data_i[16384 +: 2048]);
wire [2047:0] v_373;
assign v_373 = ~(v_360 & data_i[24576 +: 2048]);
wire [2047:0] v_374;
assign v_374 = ~(v_360 & data_i[32768 +: 2048]);
wire [2047:0] v_375;
assign v_375 = ~(v_360 & data_i[40960 +: 2048]);
wire [2047:0] v_376;
wire [2047:0] k1_18 = use_fixed ? {2048{fixed_i[36]}} : ((v_360 & {2048{init_i[75]}}) | (~v_360 & {2048{init_i[73]}}));
wire [2047:0] k2_18 = use_fixed ? {2048{fixed_i[37]}} : ((v_360 & {2048{init_i[74]}}) | (~v_360 & {2048{init_i[72]}}));
assign v_376 = (~k1_18 & ~v_360) |
                (~k1_18 & data_i[49152 +: 2048])  |
                (k2_18 & v_360 & ~data_i[49152 +: 2048]);
wire [2047:0] v_377;
assign v_377 = ~(v_360 & data_i[57344 +: 2048]);
wire [2047:0] v_378;
wire [2047:0] k1_19 = use_fixed ? {2048{fixed_i[38]}} : ((v_360 & {2048{init_i[79]}}) | (~v_360 & {2048{init_i[77]}}));
wire [2047:0] k2_19 = use_fixed ? {2048{fixed_i[39]}} : ((v_360 & {2048{init_i[78]}}) | (~v_360 & {2048{init_i[76]}}));
assign v_378 = (~k1_19 & ~v_360) |
                (~k1_19 & data_i[65536 +: 2048])  |
                (k2_19 & v_360 & ~data_i[65536 +: 2048]);
wire [2047:0] v_379;
wire [2047:0] k1_16 = use_fixed ? {2048{fixed_i[32]}} : ((v_360 & {2048{init_i[67]}}) | (~v_360 & {2048{init_i[65]}}));
wire [2047:0] k2_16 = use_fixed ? {2048{fixed_i[33]}} : ((v_360 & {2048{init_i[66]}}) | (~v_360 & {2048{init_i[64]}}));
assign v_379 = (~k1_16 & ~v_360) |
                (~k1_16 & data_i[71680 +: 2048])  |
                (k2_16 & v_360 & ~data_i[71680 +: 2048]);
wire [2047:0] v_380;
assign v_380 = ~(data_i[2048 +: 2048] & v_242 & v_334 & v_371);
wire [2047:0] v_381;
assign v_381 = ~(v_246 & v_336 & v_372 & data_i[10240 +: 2048]);
wire [2047:0] v_386;
assign v_386 = ~(v_250 & v_338 & v_373 & data_i[18432 +: 2048]);
wire [2047:0] v_393;
assign v_393 = ~(v_254 & v_340 & v_374 & data_i[26624 +: 2048]);
wire [2047:0] v_399;
assign v_399 = ~(v_255 & v_342 & v_375 & data_i[34816 +: 2048]);
wire [2047:0] v_404;
assign v_404 = ~(v_256 & v_344 & v_376 & data_i[43008 +: 2048]);
wire [2047:0] v_407;
assign v_407 = ~(v_257 & v_345 & v_377 & data_i[51200 +: 2048]);
wire [2047:0] v_411;
assign v_411 = ~(v_258 & v_346 & v_378 & data_i[59392 +: 2048]);
wire [2047:0] v_414;
assign v_414 = ~(v_259 & v_347 & v_379 & data_i[67584 +: 2048]);
wire [2047:0] v_415;
assign v_415 = ~v_380;
wire [2047:0] v_417;
assign v_417 = ~v_393;
wire [2047:0] v_418;
assign v_418 = ~v_404;
wire [2047:0] v_419;
assign v_419 = ~v_407;
wire [2047:0] v_420;
assign v_420 = ~v_411;
wire [2047:0] v_416;
assign v_416 = (v_381 & v_386 & v_393 & v_399 & v_404 & v_407 & v_411 & v_414);
wire [2047:0] v_422;
assign v_422 = ~(v_386 & v_417);
wire [2047:0] v_425;
assign v_425 = ~(v_386 & v_393 & v_418 & v_399);
wire [2047:0] v_428;
assign v_428 = ~(v_399 & v_393 & v_419);
wire [2047:0] v_429;
assign v_429 = ~(v_386 & v_393 & v_407 & v_420);
wire [2047:0] v_421;
assign v_421 = ~(v_415 | v_416);
wire [2047:0] v_430;
assign v_430 = ~(v_381 & v_386 & v_422 & v_399);
wire [2047:0] v_431;
assign v_431 = ~(v_381 & v_386 & v_425 & v_428);
wire [2047:0] v_432;
assign v_432 = ~(v_381 & v_422 & v_425 & v_429);
assign data_o[0 +: 2048] = v_223;
assign data_o[2048 +: 2048] = v_329;
assign data_o[4096 +: 2048] = v_370;
assign data_o[6144 +: 2048] = v_421;
assign data_o[8192 +: 2048] = v_430;
assign data_o[10240 +: 2048] = v_431;
assign data_o[12288 +: 2048] = v_432;
endmodule
`timescale 1ns/1ps
module tb_c432_g32;
    localparam G=32, PI=36, PO=7, N=20000, L=2048, M=(N+L-1)/L;
    reg [L*PI-1:0] vectors [0:M-1], data;
    reg [2*G-1:0] fixed_key;
    reg [4*G-1:0] inits;
    reg use_fixed;
    wire [L*PO-1:0] original, actual;
    reg [L-1:0] valid, difference, any_difference;
    integer vector_errors, bit_errors;
    localparam [4*G-1:0] GOOD = {G{4'hc}}, BAD={G{4'h3}};
    lift_original ref_dut(.data_i(data), .data_o(original));
    lift_locked dut(.data_i(data), .data_o(actual), .fixed_i(fixed_key), .init_i(inits), .use_fixed(use_fixed));
    initial begin
        $readmemb("vectors.mem",vectors);
        for (integer scenario=0; scenario<G+6; scenario=scenario+1) begin
            use_fixed=scenario>=G+2;
            inits=GOOD;
            fixed_key='0;
            if (scenario==1) inits=BAD;
            if (scenario>=2 && scenario<G+2) inits[(scenario-2)*4 +: 4]=4'h3;
            case (scenario-G-2)
                0: fixed_key='0;
                1: fixed_key='1;
                2: fixed_key=64'h5555555555555555;
                3: fixed_key=64'h3036eb3cce08dc73;
            endcase
            vector_errors=0;
            bit_errors=0;
            for (integer batch=0; batch<M; batch=batch+1) begin
                data=vectors[batch];
                valid='1;
                if (N-batch*L<L) valid=valid >> (L-(N-batch*L));
                #1;
                if ((^data===1'bx) || (^original===1'bx) || (^actual===1'bx))
                    $fatal(1,"X/Z at scenario %0d batch %0d",scenario,batch);
                any_difference='0;
                for (integer b=0; b<PO; b=b+1) begin
                    difference=(original[b*L +: L]^actual[b*L +: L]) & valid;
                    any_difference=any_difference | difference;
                    bit_errors=bit_errors+$countones(difference);
                end
                vector_errors=vector_errors+$countones(any_difference);
            end
            if (scenario==0) begin
                if (vector_errors!=0 || bit_errors!=0) $fatal(1,"T1 mismatch");
                $display("METRIC,T1,good,%0d,%0d,%0d,%0d",vector_errors,bit_errors,N,N*PO);
            end else if (scenario==1)
                $display("METRIC,T2,all_bad,%0d,%0d,%0d,%0d",vector_errors,bit_errors,N,N*PO);
            else if (scenario<G+2)
                $display("METRIC,T3,%0d,%0d,%0d,%0d,%0d",scenario-2,vector_errors,bit_errors,N,N*PO);
            else
                $display("METRIC,T4,%b,%0d,%0d,%0d,%0d",fixed_key,vector_errors,bit_errors,N,N*PO);
        end
        $display("PASS tb_c432_g32");
        $finish;
    end
endmodule

