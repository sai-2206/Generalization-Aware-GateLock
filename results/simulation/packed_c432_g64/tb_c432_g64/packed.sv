module lift_original(input wire [9215:0] data_i, output wire [1791:0] data_o);
wire [255:0] v_118;
assign v_118 = ~data_i[0 +: 256];
wire [255:0] v_119;
assign v_119 = ~data_i[256 +: 256];
wire [255:0] v_122;
assign v_122 = ~data_i[768 +: 256];
wire [255:0] v_123;
assign v_123 = ~data_i[1280 +: 256];
wire [255:0] v_126;
assign v_126 = ~data_i[1792 +: 256];
wire [255:0] v_127;
assign v_127 = ~data_i[2304 +: 256];
wire [255:0] v_130;
assign v_130 = ~data_i[2816 +: 256];
wire [255:0] v_131;
assign v_131 = ~data_i[3328 +: 256];
wire [255:0] v_134;
assign v_134 = ~data_i[3840 +: 256];
wire [255:0] v_135;
assign v_135 = ~data_i[4352 +: 256];
wire [255:0] v_138;
assign v_138 = ~data_i[4864 +: 256];
wire [255:0] v_139;
assign v_139 = ~data_i[5376 +: 256];
wire [255:0] v_142;
assign v_142 = ~data_i[5888 +: 256];
wire [255:0] v_143;
assign v_143 = ~data_i[6400 +: 256];
wire [255:0] v_146;
assign v_146 = ~data_i[6912 +: 256];
wire [255:0] v_147;
assign v_147 = ~data_i[7424 +: 256];
wire [255:0] v_150;
assign v_150 = ~data_i[7936 +: 256];
wire [255:0] v_151;
assign v_151 = ~data_i[8448 +: 256];
wire [255:0] v_154;
assign v_154 = ~(v_118 & data_i[256 +: 256]);
wire [255:0] v_157;
assign v_157 = ~(data_i[512 +: 256] | v_119);
wire [255:0] v_158;
assign v_158 = ~(data_i[1024 +: 256] | v_119);
wire [255:0] v_159;
assign v_159 = ~(v_122 & data_i[1280 +: 256]);
wire [255:0] v_183;
assign v_183 = ~(data_i[1536 +: 256] | v_123);
wire [255:0] v_184;
assign v_184 = ~(data_i[2048 +: 256] | v_123);
wire [255:0] v_162;
assign v_162 = ~(v_126 & data_i[2304 +: 256]);
wire [255:0] v_185;
assign v_185 = ~(data_i[2560 +: 256] | v_127);
wire [255:0] v_186;
assign v_186 = ~(data_i[3072 +: 256] | v_127);
wire [255:0] v_165;
assign v_165 = ~(v_130 & data_i[3328 +: 256]);
wire [255:0] v_187;
assign v_187 = ~(data_i[3584 +: 256] | v_131);
wire [255:0] v_188;
assign v_188 = ~(data_i[4096 +: 256] | v_131);
wire [255:0] v_168;
assign v_168 = ~(v_134 & data_i[4352 +: 256]);
wire [255:0] v_189;
assign v_189 = ~(data_i[4608 +: 256] | v_135);
wire [255:0] v_190;
assign v_190 = ~(data_i[5120 +: 256] | v_135);
wire [255:0] v_171;
assign v_171 = ~(v_138 & data_i[5376 +: 256]);
wire [255:0] v_191;
assign v_191 = ~(data_i[5632 +: 256] | v_139);
wire [255:0] v_192;
assign v_192 = ~(data_i[6144 +: 256] | v_139);
wire [255:0] v_174;
assign v_174 = ~(v_142 & data_i[6400 +: 256]);
wire [255:0] v_193;
assign v_193 = ~(data_i[6656 +: 256] | v_143);
wire [255:0] v_194;
assign v_194 = ~(data_i[7168 +: 256] | v_143);
wire [255:0] v_177;
assign v_177 = ~(v_146 & data_i[7424 +: 256]);
wire [255:0] v_195;
assign v_195 = ~(data_i[7680 +: 256] | v_147);
wire [255:0] v_196;
assign v_196 = ~(data_i[8192 +: 256] | v_147);
wire [255:0] v_180;
assign v_180 = ~(v_150 & data_i[8448 +: 256]);
wire [255:0] v_197;
assign v_197 = ~(data_i[8704 +: 256] | v_151);
wire [255:0] v_198;
assign v_198 = ~(data_i[8960 +: 256] | v_151);
wire [255:0] v_199;
assign v_199 = (v_154 & v_159 & v_162 & v_165 & v_168 & v_171 & v_174 & v_177 & v_180);
wire [255:0] v_203;
assign v_203 = ~v_199;
wire [255:0] v_213;
assign v_213 = ~v_199;
wire [255:0] v_223;
assign v_223 = ~v_199;
wire [255:0] v_224;
assign v_224 = (v_203 ^ v_154);
wire [255:0] v_227;
assign v_227 = (v_203 ^ v_159);
wire [255:0] v_230;
assign v_230 = (v_203 ^ v_162);
wire [255:0] v_233;
assign v_233 = (v_203 ^ v_165);
wire [255:0] v_236;
assign v_236 = (v_203 ^ v_168);
wire [255:0] v_239;
assign v_239 = (v_203 ^ v_171);
wire [255:0] v_243;
assign v_243 = (v_203 ^ v_174);
wire [255:0] v_247;
assign v_247 = (v_203 ^ v_177);
wire [255:0] v_251;
assign v_251 = (v_203 ^ v_180);
wire [255:0] v_242;
assign v_242 = ~(data_i[0 +: 256] & v_213);
wire [255:0] v_246;
assign v_246 = ~(v_213 & data_i[768 +: 256]);
wire [255:0] v_250;
assign v_250 = ~(v_213 & data_i[1792 +: 256]);
wire [255:0] v_254;
assign v_254 = ~(v_213 & data_i[2816 +: 256]);
wire [255:0] v_255;
assign v_255 = ~(v_213 & data_i[3840 +: 256]);
wire [255:0] v_256;
assign v_256 = ~(v_213 & data_i[4864 +: 256]);
wire [255:0] v_257;
assign v_257 = ~(v_213 & data_i[5888 +: 256]);
wire [255:0] v_258;
assign v_258 = ~(v_213 & data_i[6912 +: 256]);
wire [255:0] v_259;
assign v_259 = ~(v_213 & data_i[7936 +: 256]);
wire [255:0] v_260;
assign v_260 = ~(v_224 & v_157);
wire [255:0] v_263;
assign v_263 = ~(v_224 & v_158);
wire [255:0] v_264;
assign v_264 = ~(v_227 & v_183);
wire [255:0] v_288;
assign v_288 = ~(v_227 & v_184);
wire [255:0] v_267;
assign v_267 = ~(v_230 & v_185);
wire [255:0] v_289;
assign v_289 = ~(v_230 & v_186);
wire [255:0] v_270;
assign v_270 = ~(v_233 & v_187);
wire [255:0] v_290;
assign v_290 = ~(v_233 & v_188);
wire [255:0] v_273;
assign v_273 = ~(v_236 & v_189);
wire [255:0] v_291;
assign v_291 = ~(v_236 & v_190);
wire [255:0] v_276;
assign v_276 = ~(v_239 & v_191);
wire [255:0] v_292;
assign v_292 = ~(v_239 & v_192);
wire [255:0] v_279;
assign v_279 = ~(v_243 & v_193);
wire [255:0] v_293;
assign v_293 = ~(v_243 & v_194);
wire [255:0] v_282;
assign v_282 = ~(v_247 & v_195);
wire [255:0] v_294;
assign v_294 = ~(v_247 & v_196);
wire [255:0] v_285;
assign v_285 = ~(v_251 & v_197);
wire [255:0] v_295;
assign v_295 = ~(v_251 & v_198);
wire [255:0] v_300;
assign v_300 = ~v_263;
wire [255:0] v_301;
assign v_301 = ~v_288;
wire [255:0] v_302;
assign v_302 = ~v_289;
wire [255:0] v_303;
assign v_303 = ~v_290;
wire [255:0] v_304;
assign v_304 = ~v_291;
wire [255:0] v_305;
assign v_305 = ~v_292;
wire [255:0] v_306;
assign v_306 = ~v_293;
wire [255:0] v_307;
assign v_307 = ~v_294;
wire [255:0] v_296;
assign v_296 = (v_260 & v_264 & v_267 & v_270 & v_273 & v_276 & v_279 & v_282 & v_285);
wire [255:0] v_308;
assign v_308 = ~v_295;
wire [255:0] v_309;
assign v_309 = ~v_296;
wire [255:0] v_319;
assign v_319 = ~v_296;
wire [255:0] v_329;
assign v_329 = ~v_296;
wire [255:0] v_330;
assign v_330 = (v_309 ^ v_260);
wire [255:0] v_331;
assign v_331 = (v_309 ^ v_264);
wire [255:0] v_332;
assign v_332 = (v_309 ^ v_267);
wire [255:0] v_333;
assign v_333 = (v_309 ^ v_270);
wire [255:0] v_335;
assign v_335 = (v_309 ^ v_273);
wire [255:0] v_337;
assign v_337 = (v_309 ^ v_276);
wire [255:0] v_339;
assign v_339 = (v_309 ^ v_279);
wire [255:0] v_341;
assign v_341 = (v_309 ^ v_282);
wire [255:0] v_343;
assign v_343 = (v_309 ^ v_285);
wire [255:0] v_334;
assign v_334 = ~(data_i[512 +: 256] & v_319);
wire [255:0] v_336;
assign v_336 = ~(v_319 & data_i[1536 +: 256]);
wire [255:0] v_338;
assign v_338 = ~(v_319 & data_i[2560 +: 256]);
wire [255:0] v_340;
assign v_340 = ~(v_319 & data_i[3584 +: 256]);
wire [255:0] v_342;
assign v_342 = ~(v_319 & data_i[4608 +: 256]);
wire [255:0] v_344;
assign v_344 = ~(v_319 & data_i[5632 +: 256]);
wire [255:0] v_345;
assign v_345 = ~(v_319 & data_i[6656 +: 256]);
wire [255:0] v_346;
assign v_346 = ~(v_319 & data_i[7680 +: 256]);
wire [255:0] v_347;
assign v_347 = ~(v_319 & data_i[8704 +: 256]);
wire [255:0] v_348;
assign v_348 = ~(v_330 & v_300);
wire [255:0] v_349;
assign v_349 = ~(v_331 & v_301);
wire [255:0] v_350;
assign v_350 = ~(v_332 & v_302);
wire [255:0] v_351;
assign v_351 = ~(v_333 & v_303);
wire [255:0] v_352;
assign v_352 = ~(v_335 & v_304);
wire [255:0] v_353;
assign v_353 = ~(v_337 & v_305);
wire [255:0] v_354;
assign v_354 = ~(v_339 & v_306);
wire [255:0] v_355;
assign v_355 = ~(v_341 & v_307);
wire [255:0] v_356;
assign v_356 = ~(v_343 & v_308);
wire [255:0] v_357;
assign v_357 = (v_348 & v_349 & v_350 & v_351 & v_352 & v_353 & v_354 & v_355 & v_356);
wire [255:0] v_360;
assign v_360 = ~v_357;
wire [255:0] v_370;
assign v_370 = ~v_357;
wire [255:0] v_371;
assign v_371 = ~(data_i[1024 +: 256] & v_360);
wire [255:0] v_372;
assign v_372 = ~(v_360 & data_i[2048 +: 256]);
wire [255:0] v_373;
assign v_373 = ~(v_360 & data_i[3072 +: 256]);
wire [255:0] v_374;
assign v_374 = ~(v_360 & data_i[4096 +: 256]);
wire [255:0] v_375;
assign v_375 = ~(v_360 & data_i[5120 +: 256]);
wire [255:0] v_376;
assign v_376 = ~(v_360 & data_i[6144 +: 256]);
wire [255:0] v_377;
assign v_377 = ~(v_360 & data_i[7168 +: 256]);
wire [255:0] v_378;
assign v_378 = ~(v_360 & data_i[8192 +: 256]);
wire [255:0] v_379;
assign v_379 = ~(v_360 & data_i[8960 +: 256]);
wire [255:0] v_380;
assign v_380 = ~(data_i[256 +: 256] & v_242 & v_334 & v_371);
wire [255:0] v_381;
assign v_381 = ~(v_246 & v_336 & v_372 & data_i[1280 +: 256]);
wire [255:0] v_386;
assign v_386 = ~(v_250 & v_338 & v_373 & data_i[2304 +: 256]);
wire [255:0] v_393;
assign v_393 = ~(v_254 & v_340 & v_374 & data_i[3328 +: 256]);
wire [255:0] v_399;
assign v_399 = ~(v_255 & v_342 & v_375 & data_i[4352 +: 256]);
wire [255:0] v_404;
assign v_404 = ~(v_256 & v_344 & v_376 & data_i[5376 +: 256]);
wire [255:0] v_407;
assign v_407 = ~(v_257 & v_345 & v_377 & data_i[6400 +: 256]);
wire [255:0] v_411;
assign v_411 = ~(v_258 & v_346 & v_378 & data_i[7424 +: 256]);
wire [255:0] v_414;
assign v_414 = ~(v_259 & v_347 & v_379 & data_i[8448 +: 256]);
wire [255:0] v_415;
assign v_415 = ~v_380;
wire [255:0] v_417;
assign v_417 = ~v_393;
wire [255:0] v_418;
assign v_418 = ~v_404;
wire [255:0] v_419;
assign v_419 = ~v_407;
wire [255:0] v_420;
assign v_420 = ~v_411;
wire [255:0] v_416;
assign v_416 = (v_381 & v_386 & v_393 & v_399 & v_404 & v_407 & v_411 & v_414);
wire [255:0] v_422;
assign v_422 = ~(v_386 & v_417);
wire [255:0] v_425;
assign v_425 = ~(v_386 & v_393 & v_418 & v_399);
wire [255:0] v_428;
assign v_428 = ~(v_399 & v_393 & v_419);
wire [255:0] v_429;
assign v_429 = ~(v_386 & v_393 & v_407 & v_420);
wire [255:0] v_421;
assign v_421 = ~(v_415 | v_416);
wire [255:0] v_430;
assign v_430 = ~(v_381 & v_386 & v_422 & v_399);
wire [255:0] v_431;
assign v_431 = ~(v_381 & v_386 & v_425 & v_428);
wire [255:0] v_432;
assign v_432 = ~(v_381 & v_422 & v_425 & v_429);
assign data_o[0 +: 256] = v_223;
assign data_o[256 +: 256] = v_329;
assign data_o[512 +: 256] = v_370;
assign data_o[768 +: 256] = v_421;
assign data_o[1024 +: 256] = v_430;
assign data_o[1280 +: 256] = v_431;
assign data_o[1536 +: 256] = v_432;
endmodule
module lift_locked(input wire [9215:0] data_i, output wire [1791:0] data_o, input wire [127:0] fixed_i, input wire [255:0] init_i, input wire use_fixed);
wire [255:0] v_118;
assign v_118 = ~data_i[0 +: 256];
wire [255:0] v_119;
assign v_119 = ~data_i[256 +: 256];
wire [255:0] v_122;
assign v_122 = ~data_i[768 +: 256];
wire [255:0] v_123;
assign v_123 = ~data_i[1280 +: 256];
wire [255:0] v_126;
assign v_126 = ~data_i[1792 +: 256];
wire [255:0] v_127;
assign v_127 = ~data_i[2304 +: 256];
wire [255:0] v_130;
assign v_130 = ~data_i[2816 +: 256];
wire [255:0] v_131;
assign v_131 = ~data_i[3328 +: 256];
wire [255:0] v_134;
assign v_134 = ~data_i[3840 +: 256];
wire [255:0] v_135;
assign v_135 = ~data_i[4352 +: 256];
wire [255:0] v_138;
assign v_138 = ~data_i[4864 +: 256];
wire [255:0] v_139;
assign v_139 = ~data_i[5376 +: 256];
wire [255:0] v_142;
assign v_142 = ~data_i[5888 +: 256];
wire [255:0] v_143;
assign v_143 = ~data_i[6400 +: 256];
wire [255:0] v_146;
assign v_146 = ~data_i[6912 +: 256];
wire [255:0] v_147;
assign v_147 = ~data_i[7424 +: 256];
wire [255:0] v_150;
assign v_150 = ~data_i[7936 +: 256];
wire [255:0] v_151;
assign v_151 = ~data_i[8448 +: 256];
wire [255:0] v_154;
assign v_154 = ~(v_118 & data_i[256 +: 256]);
wire [255:0] v_157;
wire [255:0] k1_12 = use_fixed ? {256{fixed_i[24]}} : ((data_i[512 +: 256] & {256{init_i[51]}}) | (~data_i[512 +: 256] & {256{init_i[49]}}));
wire [255:0] k2_12 = use_fixed ? {256{fixed_i[25]}} : ((data_i[512 +: 256] & {256{init_i[50]}}) | (~data_i[512 +: 256] & {256{init_i[48]}}));
assign v_157 = (~k1_12 & data_i[512 +: 256]) |
                (~k1_12 & ~v_119) |
                (k2_12 & ~data_i[512 +: 256] & v_119);
wire [255:0] v_158;
wire [255:0] k1_21 = use_fixed ? {256{fixed_i[42]}} : ((data_i[1024 +: 256] & {256{init_i[87]}}) | (~data_i[1024 +: 256] & {256{init_i[85]}}));
wire [255:0] k2_21 = use_fixed ? {256{fixed_i[43]}} : ((data_i[1024 +: 256] & {256{init_i[86]}}) | (~data_i[1024 +: 256] & {256{init_i[84]}}));
assign v_158 = (~k1_21 & data_i[1024 +: 256]) |
                (~k1_21 & ~v_119) |
                (k2_21 & ~data_i[1024 +: 256] & v_119);
wire [255:0] v_159;
wire [255:0] k1_40 = use_fixed ? {256{fixed_i[80]}} : ((v_122 & {256{init_i[163]}}) | (~v_122 & {256{init_i[161]}}));
wire [255:0] k2_40 = use_fixed ? {256{fixed_i[81]}} : ((v_122 & {256{init_i[162]}}) | (~v_122 & {256{init_i[160]}}));
assign v_159 = (~k1_40 & ~v_122) |
                (~k1_40 & data_i[1280 +: 256])  |
                (k2_40 & v_122 & ~data_i[1280 +: 256]);
wire [255:0] v_183;
wire [255:0] k1_2 = use_fixed ? {256{fixed_i[4]}} : ((data_i[1536 +: 256] & {256{init_i[11]}}) | (~data_i[1536 +: 256] & {256{init_i[9]}}));
wire [255:0] k2_2 = use_fixed ? {256{fixed_i[5]}} : ((data_i[1536 +: 256] & {256{init_i[10]}}) | (~data_i[1536 +: 256] & {256{init_i[8]}}));
assign v_183 = (~k1_2 & data_i[1536 +: 256]) |
                (~k1_2 & ~v_123) |
                (k2_2 & ~data_i[1536 +: 256] & v_123);
wire [255:0] v_184;
wire [255:0] k1_39 = use_fixed ? {256{fixed_i[78]}} : ((data_i[2048 +: 256] & {256{init_i[159]}}) | (~data_i[2048 +: 256] & {256{init_i[157]}}));
wire [255:0] k2_39 = use_fixed ? {256{fixed_i[79]}} : ((data_i[2048 +: 256] & {256{init_i[158]}}) | (~data_i[2048 +: 256] & {256{init_i[156]}}));
assign v_184 = (~k1_39 & data_i[2048 +: 256]) |
                (~k1_39 & ~v_123) |
                (k2_39 & ~data_i[2048 +: 256] & v_123);
wire [255:0] v_162;
wire [255:0] k1_36 = use_fixed ? {256{fixed_i[72]}} : ((v_126 & {256{init_i[147]}}) | (~v_126 & {256{init_i[145]}}));
wire [255:0] k2_36 = use_fixed ? {256{fixed_i[73]}} : ((v_126 & {256{init_i[146]}}) | (~v_126 & {256{init_i[144]}}));
assign v_162 = (~k1_36 & ~v_126) |
                (~k1_36 & data_i[2304 +: 256])  |
                (k2_36 & v_126 & ~data_i[2304 +: 256]);
wire [255:0] v_185;
assign v_185 = ~(data_i[2560 +: 256] | v_127);
wire [255:0] v_186;
assign v_186 = ~(data_i[3072 +: 256] | v_127);
wire [255:0] v_165;
wire [255:0] k1_5 = use_fixed ? {256{fixed_i[10]}} : ((v_130 & {256{init_i[23]}}) | (~v_130 & {256{init_i[21]}}));
wire [255:0] k2_5 = use_fixed ? {256{fixed_i[11]}} : ((v_130 & {256{init_i[22]}}) | (~v_130 & {256{init_i[20]}}));
assign v_165 = (~k1_5 & ~v_130) |
                (~k1_5 & data_i[3328 +: 256])  |
                (k2_5 & v_130 & ~data_i[3328 +: 256]);
wire [255:0] v_187;
wire [255:0] k1_34 = use_fixed ? {256{fixed_i[68]}} : ((data_i[3584 +: 256] & {256{init_i[139]}}) | (~data_i[3584 +: 256] & {256{init_i[137]}}));
wire [255:0] k2_34 = use_fixed ? {256{fixed_i[69]}} : ((data_i[3584 +: 256] & {256{init_i[138]}}) | (~data_i[3584 +: 256] & {256{init_i[136]}}));
assign v_187 = (~k1_34 & data_i[3584 +: 256]) |
                (~k1_34 & ~v_131) |
                (k2_34 & ~data_i[3584 +: 256] & v_131);
wire [255:0] v_188;
assign v_188 = ~(data_i[4096 +: 256] | v_131);
wire [255:0] v_168;
assign v_168 = ~(v_134 & data_i[4352 +: 256]);
wire [255:0] v_189;
assign v_189 = ~(data_i[4608 +: 256] | v_135);
wire [255:0] v_190;
wire [255:0] k1_4 = use_fixed ? {256{fixed_i[8]}} : ((data_i[5120 +: 256] & {256{init_i[19]}}) | (~data_i[5120 +: 256] & {256{init_i[17]}}));
wire [255:0] k2_4 = use_fixed ? {256{fixed_i[9]}} : ((data_i[5120 +: 256] & {256{init_i[18]}}) | (~data_i[5120 +: 256] & {256{init_i[16]}}));
assign v_190 = (~k1_4 & data_i[5120 +: 256]) |
                (~k1_4 & ~v_135) |
                (k2_4 & ~data_i[5120 +: 256] & v_135);
wire [255:0] v_171;
assign v_171 = ~(v_138 & data_i[5376 +: 256]);
wire [255:0] v_191;
wire [255:0] k1_10 = use_fixed ? {256{fixed_i[20]}} : ((data_i[5632 +: 256] & {256{init_i[43]}}) | (~data_i[5632 +: 256] & {256{init_i[41]}}));
wire [255:0] k2_10 = use_fixed ? {256{fixed_i[21]}} : ((data_i[5632 +: 256] & {256{init_i[42]}}) | (~data_i[5632 +: 256] & {256{init_i[40]}}));
assign v_191 = (~k1_10 & data_i[5632 +: 256]) |
                (~k1_10 & ~v_139) |
                (k2_10 & ~data_i[5632 +: 256] & v_139);
wire [255:0] v_192;
wire [255:0] k1_56 = use_fixed ? {256{fixed_i[112]}} : ((data_i[6144 +: 256] & {256{init_i[227]}}) | (~data_i[6144 +: 256] & {256{init_i[225]}}));
wire [255:0] k2_56 = use_fixed ? {256{fixed_i[113]}} : ((data_i[6144 +: 256] & {256{init_i[226]}}) | (~data_i[6144 +: 256] & {256{init_i[224]}}));
assign v_192 = (~k1_56 & data_i[6144 +: 256]) |
                (~k1_56 & ~v_139) |
                (k2_56 & ~data_i[6144 +: 256] & v_139);
wire [255:0] v_174;
wire [255:0] k1_20 = use_fixed ? {256{fixed_i[40]}} : ((v_142 & {256{init_i[83]}}) | (~v_142 & {256{init_i[81]}}));
wire [255:0] k2_20 = use_fixed ? {256{fixed_i[41]}} : ((v_142 & {256{init_i[82]}}) | (~v_142 & {256{init_i[80]}}));
assign v_174 = (~k1_20 & ~v_142) |
                (~k1_20 & data_i[6400 +: 256])  |
                (k2_20 & v_142 & ~data_i[6400 +: 256]);
wire [255:0] v_193;
wire [255:0] k1_31 = use_fixed ? {256{fixed_i[62]}} : ((data_i[6656 +: 256] & {256{init_i[127]}}) | (~data_i[6656 +: 256] & {256{init_i[125]}}));
wire [255:0] k2_31 = use_fixed ? {256{fixed_i[63]}} : ((data_i[6656 +: 256] & {256{init_i[126]}}) | (~data_i[6656 +: 256] & {256{init_i[124]}}));
assign v_193 = (~k1_31 & data_i[6656 +: 256]) |
                (~k1_31 & ~v_143) |
                (k2_31 & ~data_i[6656 +: 256] & v_143);
wire [255:0] v_194;
wire [255:0] k1_11 = use_fixed ? {256{fixed_i[22]}} : ((data_i[7168 +: 256] & {256{init_i[47]}}) | (~data_i[7168 +: 256] & {256{init_i[45]}}));
wire [255:0] k2_11 = use_fixed ? {256{fixed_i[23]}} : ((data_i[7168 +: 256] & {256{init_i[46]}}) | (~data_i[7168 +: 256] & {256{init_i[44]}}));
assign v_194 = (~k1_11 & data_i[7168 +: 256]) |
                (~k1_11 & ~v_143) |
                (k2_11 & ~data_i[7168 +: 256] & v_143);
wire [255:0] v_177;
wire [255:0] k1_1 = use_fixed ? {256{fixed_i[2]}} : ((v_146 & {256{init_i[7]}}) | (~v_146 & {256{init_i[5]}}));
wire [255:0] k2_1 = use_fixed ? {256{fixed_i[3]}} : ((v_146 & {256{init_i[6]}}) | (~v_146 & {256{init_i[4]}}));
assign v_177 = (~k1_1 & ~v_146) |
                (~k1_1 & data_i[7424 +: 256])  |
                (k2_1 & v_146 & ~data_i[7424 +: 256]);
wire [255:0] v_195;
assign v_195 = ~(data_i[7680 +: 256] | v_147);
wire [255:0] v_196;
wire [255:0] k1_41 = use_fixed ? {256{fixed_i[82]}} : ((data_i[8192 +: 256] & {256{init_i[167]}}) | (~data_i[8192 +: 256] & {256{init_i[165]}}));
wire [255:0] k2_41 = use_fixed ? {256{fixed_i[83]}} : ((data_i[8192 +: 256] & {256{init_i[166]}}) | (~data_i[8192 +: 256] & {256{init_i[164]}}));
assign v_196 = (~k1_41 & data_i[8192 +: 256]) |
                (~k1_41 & ~v_147) |
                (k2_41 & ~data_i[8192 +: 256] & v_147);
wire [255:0] v_180;
wire [255:0] k1_47 = use_fixed ? {256{fixed_i[94]}} : ((v_150 & {256{init_i[191]}}) | (~v_150 & {256{init_i[189]}}));
wire [255:0] k2_47 = use_fixed ? {256{fixed_i[95]}} : ((v_150 & {256{init_i[190]}}) | (~v_150 & {256{init_i[188]}}));
assign v_180 = (~k1_47 & ~v_150) |
                (~k1_47 & data_i[8448 +: 256])  |
                (k2_47 & v_150 & ~data_i[8448 +: 256]);
wire [255:0] v_197;
assign v_197 = ~(data_i[8704 +: 256] | v_151);
wire [255:0] v_198;
assign v_198 = ~(data_i[8960 +: 256] | v_151);
wire [255:0] v_199;
assign v_199 = (v_154 & v_159 & v_162 & v_165 & v_168 & v_171 & v_174 & v_177 & v_180);
wire [255:0] v_203;
assign v_203 = ~v_199;
wire [255:0] v_213;
assign v_213 = ~v_199;
wire [255:0] v_223;
assign v_223 = ~v_199;
wire [255:0] v_224;
assign v_224 = (v_203 ^ v_154);
wire [255:0] v_227;
wire [255:0] k1_58 = use_fixed ? {256{fixed_i[116]}} : ((v_203 & {256{init_i[235]}}) | (~v_203 & {256{init_i[233]}}));
wire [255:0] k2_58 = use_fixed ? {256{fixed_i[117]}} : ((v_203 & {256{init_i[234]}}) | (~v_203 & {256{init_i[232]}}));
assign v_227 = (~k1_58 & v_159) |
                ( k2_58 & ~v_159) |
                ( k1_58 & ~v_203 & ~v_159);
wire [255:0] v_230;
wire [255:0] k1_22 = use_fixed ? {256{fixed_i[44]}} : ((v_203 & {256{init_i[91]}}) | (~v_203 & {256{init_i[89]}}));
wire [255:0] k2_22 = use_fixed ? {256{fixed_i[45]}} : ((v_203 & {256{init_i[90]}}) | (~v_203 & {256{init_i[88]}}));
assign v_230 = (~k1_22 & v_162) |
                ( k2_22 & ~v_162) |
                ( k1_22 & ~v_203 & ~v_162);
wire [255:0] v_233;
wire [255:0] k1_44 = use_fixed ? {256{fixed_i[88]}} : ((v_203 & {256{init_i[179]}}) | (~v_203 & {256{init_i[177]}}));
wire [255:0] k2_44 = use_fixed ? {256{fixed_i[89]}} : ((v_203 & {256{init_i[178]}}) | (~v_203 & {256{init_i[176]}}));
assign v_233 = (~k1_44 & v_165) |
                ( k2_44 & ~v_165) |
                ( k1_44 & ~v_203 & ~v_165);
wire [255:0] v_236;
wire [255:0] k1_13 = use_fixed ? {256{fixed_i[26]}} : ((v_203 & {256{init_i[55]}}) | (~v_203 & {256{init_i[53]}}));
wire [255:0] k2_13 = use_fixed ? {256{fixed_i[27]}} : ((v_203 & {256{init_i[54]}}) | (~v_203 & {256{init_i[52]}}));
assign v_236 = (~k1_13 & v_168) |
                ( k2_13 & ~v_168) |
                ( k1_13 & ~v_203 & ~v_168);
wire [255:0] v_239;
wire [255:0] k1_61 = use_fixed ? {256{fixed_i[122]}} : ((v_203 & {256{init_i[247]}}) | (~v_203 & {256{init_i[245]}}));
wire [255:0] k2_61 = use_fixed ? {256{fixed_i[123]}} : ((v_203 & {256{init_i[246]}}) | (~v_203 & {256{init_i[244]}}));
assign v_239 = (~k1_61 & v_171) |
                ( k2_61 & ~v_171) |
                ( k1_61 & ~v_203 & ~v_171);
wire [255:0] v_243;
wire [255:0] k1_52 = use_fixed ? {256{fixed_i[104]}} : ((v_203 & {256{init_i[211]}}) | (~v_203 & {256{init_i[209]}}));
wire [255:0] k2_52 = use_fixed ? {256{fixed_i[105]}} : ((v_203 & {256{init_i[210]}}) | (~v_203 & {256{init_i[208]}}));
assign v_243 = (~k1_52 & v_174) |
                ( k2_52 & ~v_174) |
                ( k1_52 & ~v_203 & ~v_174);
wire [255:0] v_247;
wire [255:0] k1_30 = use_fixed ? {256{fixed_i[60]}} : ((v_203 & {256{init_i[123]}}) | (~v_203 & {256{init_i[121]}}));
wire [255:0] k2_30 = use_fixed ? {256{fixed_i[61]}} : ((v_203 & {256{init_i[122]}}) | (~v_203 & {256{init_i[120]}}));
assign v_247 = (~k1_30 & v_177) |
                ( k2_30 & ~v_177) |
                ( k1_30 & ~v_203 & ~v_177);
wire [255:0] v_251;
assign v_251 = (v_203 ^ v_180);
wire [255:0] v_242;
assign v_242 = ~(data_i[0 +: 256] & v_213);
wire [255:0] v_246;
assign v_246 = ~(v_213 & data_i[768 +: 256]);
wire [255:0] v_250;
wire [255:0] k1_17 = use_fixed ? {256{fixed_i[34]}} : ((v_213 & {256{init_i[71]}}) | (~v_213 & {256{init_i[69]}}));
wire [255:0] k2_17 = use_fixed ? {256{fixed_i[35]}} : ((v_213 & {256{init_i[70]}}) | (~v_213 & {256{init_i[68]}}));
assign v_250 = (~k1_17 & ~v_213) |
                (~k1_17 & data_i[1792 +: 256])  |
                (k2_17 & v_213 & ~data_i[1792 +: 256]);
wire [255:0] v_254;
wire [255:0] k1_26 = use_fixed ? {256{fixed_i[52]}} : ((v_213 & {256{init_i[107]}}) | (~v_213 & {256{init_i[105]}}));
wire [255:0] k2_26 = use_fixed ? {256{fixed_i[53]}} : ((v_213 & {256{init_i[106]}}) | (~v_213 & {256{init_i[104]}}));
assign v_254 = (~k1_26 & ~v_213) |
                (~k1_26 & data_i[2816 +: 256])  |
                (k2_26 & v_213 & ~data_i[2816 +: 256]);
wire [255:0] v_255;
wire [255:0] k1_27 = use_fixed ? {256{fixed_i[54]}} : ((v_213 & {256{init_i[111]}}) | (~v_213 & {256{init_i[109]}}));
wire [255:0] k2_27 = use_fixed ? {256{fixed_i[55]}} : ((v_213 & {256{init_i[110]}}) | (~v_213 & {256{init_i[108]}}));
assign v_255 = (~k1_27 & ~v_213) |
                (~k1_27 & data_i[3840 +: 256])  |
                (k2_27 & v_213 & ~data_i[3840 +: 256]);
wire [255:0] v_256;
wire [255:0] k1_38 = use_fixed ? {256{fixed_i[76]}} : ((v_213 & {256{init_i[155]}}) | (~v_213 & {256{init_i[153]}}));
wire [255:0] k2_38 = use_fixed ? {256{fixed_i[77]}} : ((v_213 & {256{init_i[154]}}) | (~v_213 & {256{init_i[152]}}));
assign v_256 = (~k1_38 & ~v_213) |
                (~k1_38 & data_i[4864 +: 256])  |
                (k2_38 & v_213 & ~data_i[4864 +: 256]);
wire [255:0] v_257;
wire [255:0] k1_50 = use_fixed ? {256{fixed_i[100]}} : ((v_213 & {256{init_i[203]}}) | (~v_213 & {256{init_i[201]}}));
wire [255:0] k2_50 = use_fixed ? {256{fixed_i[101]}} : ((v_213 & {256{init_i[202]}}) | (~v_213 & {256{init_i[200]}}));
assign v_257 = (~k1_50 & ~v_213) |
                (~k1_50 & data_i[5888 +: 256])  |
                (k2_50 & v_213 & ~data_i[5888 +: 256]);
wire [255:0] v_258;
wire [255:0] k1_49 = use_fixed ? {256{fixed_i[98]}} : ((v_213 & {256{init_i[199]}}) | (~v_213 & {256{init_i[197]}}));
wire [255:0] k2_49 = use_fixed ? {256{fixed_i[99]}} : ((v_213 & {256{init_i[198]}}) | (~v_213 & {256{init_i[196]}}));
assign v_258 = (~k1_49 & ~v_213) |
                (~k1_49 & data_i[6912 +: 256])  |
                (k2_49 & v_213 & ~data_i[6912 +: 256]);
wire [255:0] v_259;
wire [255:0] k1_7 = use_fixed ? {256{fixed_i[14]}} : ((v_213 & {256{init_i[31]}}) | (~v_213 & {256{init_i[29]}}));
wire [255:0] k2_7 = use_fixed ? {256{fixed_i[15]}} : ((v_213 & {256{init_i[30]}}) | (~v_213 & {256{init_i[28]}}));
assign v_259 = (~k1_7 & ~v_213) |
                (~k1_7 & data_i[7936 +: 256])  |
                (k2_7 & v_213 & ~data_i[7936 +: 256]);
wire [255:0] v_260;
wire [255:0] k1_53 = use_fixed ? {256{fixed_i[106]}} : ((v_224 & {256{init_i[215]}}) | (~v_224 & {256{init_i[213]}}));
wire [255:0] k2_53 = use_fixed ? {256{fixed_i[107]}} : ((v_224 & {256{init_i[214]}}) | (~v_224 & {256{init_i[212]}}));
assign v_260 = (~k1_53 & ~v_224) |
                (~k1_53 & v_157)  |
                (k2_53 & v_224 & ~v_157);
wire [255:0] v_263;
wire [255:0] k1_60 = use_fixed ? {256{fixed_i[120]}} : ((v_224 & {256{init_i[243]}}) | (~v_224 & {256{init_i[241]}}));
wire [255:0] k2_60 = use_fixed ? {256{fixed_i[121]}} : ((v_224 & {256{init_i[242]}}) | (~v_224 & {256{init_i[240]}}));
assign v_263 = (~k1_60 & ~v_224) |
                (~k1_60 & v_158)  |
                (k2_60 & v_224 & ~v_158);
wire [255:0] v_264;
wire [255:0] k1_37 = use_fixed ? {256{fixed_i[74]}} : ((v_227 & {256{init_i[151]}}) | (~v_227 & {256{init_i[149]}}));
wire [255:0] k2_37 = use_fixed ? {256{fixed_i[75]}} : ((v_227 & {256{init_i[150]}}) | (~v_227 & {256{init_i[148]}}));
assign v_264 = (~k1_37 & ~v_227) |
                (~k1_37 & v_183)  |
                (k2_37 & v_227 & ~v_183);
wire [255:0] v_288;
wire [255:0] k1_15 = use_fixed ? {256{fixed_i[30]}} : ((v_227 & {256{init_i[63]}}) | (~v_227 & {256{init_i[61]}}));
wire [255:0] k2_15 = use_fixed ? {256{fixed_i[31]}} : ((v_227 & {256{init_i[62]}}) | (~v_227 & {256{init_i[60]}}));
assign v_288 = (~k1_15 & ~v_227) |
                (~k1_15 & v_184)  |
                (k2_15 & v_227 & ~v_184);
wire [255:0] v_267;
wire [255:0] k1_43 = use_fixed ? {256{fixed_i[86]}} : ((v_230 & {256{init_i[175]}}) | (~v_230 & {256{init_i[173]}}));
wire [255:0] k2_43 = use_fixed ? {256{fixed_i[87]}} : ((v_230 & {256{init_i[174]}}) | (~v_230 & {256{init_i[172]}}));
assign v_267 = (~k1_43 & ~v_230) |
                (~k1_43 & v_185)  |
                (k2_43 & v_230 & ~v_185);
wire [255:0] v_289;
wire [255:0] k1_48 = use_fixed ? {256{fixed_i[96]}} : ((v_230 & {256{init_i[195]}}) | (~v_230 & {256{init_i[193]}}));
wire [255:0] k2_48 = use_fixed ? {256{fixed_i[97]}} : ((v_230 & {256{init_i[194]}}) | (~v_230 & {256{init_i[192]}}));
assign v_289 = (~k1_48 & ~v_230) |
                (~k1_48 & v_186)  |
                (k2_48 & v_230 & ~v_186);
wire [255:0] v_270;
assign v_270 = ~(v_233 & v_187);
wire [255:0] v_290;
wire [255:0] k1_29 = use_fixed ? {256{fixed_i[58]}} : ((v_233 & {256{init_i[119]}}) | (~v_233 & {256{init_i[117]}}));
wire [255:0] k2_29 = use_fixed ? {256{fixed_i[59]}} : ((v_233 & {256{init_i[118]}}) | (~v_233 & {256{init_i[116]}}));
assign v_290 = (~k1_29 & ~v_233) |
                (~k1_29 & v_188)  |
                (k2_29 & v_233 & ~v_188);
wire [255:0] v_273;
wire [255:0] k1_45 = use_fixed ? {256{fixed_i[90]}} : ((v_236 & {256{init_i[183]}}) | (~v_236 & {256{init_i[181]}}));
wire [255:0] k2_45 = use_fixed ? {256{fixed_i[91]}} : ((v_236 & {256{init_i[182]}}) | (~v_236 & {256{init_i[180]}}));
assign v_273 = (~k1_45 & ~v_236) |
                (~k1_45 & v_189)  |
                (k2_45 & v_236 & ~v_189);
wire [255:0] v_291;
assign v_291 = ~(v_236 & v_190);
wire [255:0] v_276;
assign v_276 = ~(v_239 & v_191);
wire [255:0] v_292;
wire [255:0] k1_0 = use_fixed ? {256{fixed_i[0]}} : ((v_239 & {256{init_i[3]}}) | (~v_239 & {256{init_i[1]}}));
wire [255:0] k2_0 = use_fixed ? {256{fixed_i[1]}} : ((v_239 & {256{init_i[2]}}) | (~v_239 & {256{init_i[0]}}));
assign v_292 = (~k1_0 & ~v_239) |
                (~k1_0 & v_192)  |
                (k2_0 & v_239 & ~v_192);
wire [255:0] v_279;
wire [255:0] k1_63 = use_fixed ? {256{fixed_i[126]}} : ((v_243 & {256{init_i[255]}}) | (~v_243 & {256{init_i[253]}}));
wire [255:0] k2_63 = use_fixed ? {256{fixed_i[127]}} : ((v_243 & {256{init_i[254]}}) | (~v_243 & {256{init_i[252]}}));
assign v_279 = (~k1_63 & ~v_243) |
                (~k1_63 & v_193)  |
                (k2_63 & v_243 & ~v_193);
wire [255:0] v_293;
assign v_293 = ~(v_243 & v_194);
wire [255:0] v_282;
wire [255:0] k1_9 = use_fixed ? {256{fixed_i[18]}} : ((v_247 & {256{init_i[39]}}) | (~v_247 & {256{init_i[37]}}));
wire [255:0] k2_9 = use_fixed ? {256{fixed_i[19]}} : ((v_247 & {256{init_i[38]}}) | (~v_247 & {256{init_i[36]}}));
assign v_282 = (~k1_9 & ~v_247) |
                (~k1_9 & v_195)  |
                (k2_9 & v_247 & ~v_195);
wire [255:0] v_294;
assign v_294 = ~(v_247 & v_196);
wire [255:0] v_285;
assign v_285 = ~(v_251 & v_197);
wire [255:0] v_295;
wire [255:0] k1_32 = use_fixed ? {256{fixed_i[64]}} : ((v_251 & {256{init_i[131]}}) | (~v_251 & {256{init_i[129]}}));
wire [255:0] k2_32 = use_fixed ? {256{fixed_i[65]}} : ((v_251 & {256{init_i[130]}}) | (~v_251 & {256{init_i[128]}}));
assign v_295 = (~k1_32 & ~v_251) |
                (~k1_32 & v_198)  |
                (k2_32 & v_251 & ~v_198);
wire [255:0] v_300;
assign v_300 = ~v_263;
wire [255:0] v_301;
assign v_301 = ~v_288;
wire [255:0] v_302;
assign v_302 = ~v_289;
wire [255:0] v_303;
assign v_303 = ~v_290;
wire [255:0] v_304;
assign v_304 = ~v_291;
wire [255:0] v_305;
assign v_305 = ~v_292;
wire [255:0] v_306;
assign v_306 = ~v_293;
wire [255:0] v_307;
assign v_307 = ~v_294;
wire [255:0] v_296;
assign v_296 = (v_260 & v_264 & v_267 & v_270 & v_273 & v_276 & v_279 & v_282 & v_285);
wire [255:0] v_308;
assign v_308 = ~v_295;
wire [255:0] v_309;
assign v_309 = ~v_296;
wire [255:0] v_319;
assign v_319 = ~v_296;
wire [255:0] v_329;
assign v_329 = ~v_296;
wire [255:0] v_330;
wire [255:0] k1_55 = use_fixed ? {256{fixed_i[110]}} : ((v_309 & {256{init_i[223]}}) | (~v_309 & {256{init_i[221]}}));
wire [255:0] k2_55 = use_fixed ? {256{fixed_i[111]}} : ((v_309 & {256{init_i[222]}}) | (~v_309 & {256{init_i[220]}}));
assign v_330 = (~k1_55 & v_260) |
                ( k2_55 & ~v_260) |
                ( k1_55 & ~v_309 & ~v_260);
wire [255:0] v_331;
assign v_331 = (v_309 ^ v_264);
wire [255:0] v_332;
wire [255:0] k1_33 = use_fixed ? {256{fixed_i[66]}} : ((v_309 & {256{init_i[135]}}) | (~v_309 & {256{init_i[133]}}));
wire [255:0] k2_33 = use_fixed ? {256{fixed_i[67]}} : ((v_309 & {256{init_i[134]}}) | (~v_309 & {256{init_i[132]}}));
assign v_332 = (~k1_33 & v_267) |
                ( k2_33 & ~v_267) |
                ( k1_33 & ~v_309 & ~v_267);
wire [255:0] v_333;
wire [255:0] k1_24 = use_fixed ? {256{fixed_i[48]}} : ((v_309 & {256{init_i[99]}}) | (~v_309 & {256{init_i[97]}}));
wire [255:0] k2_24 = use_fixed ? {256{fixed_i[49]}} : ((v_309 & {256{init_i[98]}}) | (~v_309 & {256{init_i[96]}}));
assign v_333 = (~k1_24 & v_270) |
                ( k2_24 & ~v_270) |
                ( k1_24 & ~v_309 & ~v_270);
wire [255:0] v_335;
wire [255:0] k1_35 = use_fixed ? {256{fixed_i[70]}} : ((v_309 & {256{init_i[143]}}) | (~v_309 & {256{init_i[141]}}));
wire [255:0] k2_35 = use_fixed ? {256{fixed_i[71]}} : ((v_309 & {256{init_i[142]}}) | (~v_309 & {256{init_i[140]}}));
assign v_335 = (~k1_35 & v_273) |
                ( k2_35 & ~v_273) |
                ( k1_35 & ~v_309 & ~v_273);
wire [255:0] v_337;
wire [255:0] k1_23 = use_fixed ? {256{fixed_i[46]}} : ((v_309 & {256{init_i[95]}}) | (~v_309 & {256{init_i[93]}}));
wire [255:0] k2_23 = use_fixed ? {256{fixed_i[47]}} : ((v_309 & {256{init_i[94]}}) | (~v_309 & {256{init_i[92]}}));
assign v_337 = (~k1_23 & v_276) |
                ( k2_23 & ~v_276) |
                ( k1_23 & ~v_309 & ~v_276);
wire [255:0] v_339;
wire [255:0] k1_14 = use_fixed ? {256{fixed_i[28]}} : ((v_309 & {256{init_i[59]}}) | (~v_309 & {256{init_i[57]}}));
wire [255:0] k2_14 = use_fixed ? {256{fixed_i[29]}} : ((v_309 & {256{init_i[58]}}) | (~v_309 & {256{init_i[56]}}));
assign v_339 = (~k1_14 & v_279) |
                ( k2_14 & ~v_279) |
                ( k1_14 & ~v_309 & ~v_279);
wire [255:0] v_341;
assign v_341 = (v_309 ^ v_282);
wire [255:0] v_343;
wire [255:0] k1_8 = use_fixed ? {256{fixed_i[16]}} : ((v_309 & {256{init_i[35]}}) | (~v_309 & {256{init_i[33]}}));
wire [255:0] k2_8 = use_fixed ? {256{fixed_i[17]}} : ((v_309 & {256{init_i[34]}}) | (~v_309 & {256{init_i[32]}}));
assign v_343 = (~k1_8 & v_285) |
                ( k2_8 & ~v_285) |
                ( k1_8 & ~v_309 & ~v_285);
wire [255:0] v_334;
assign v_334 = ~(data_i[512 +: 256] & v_319);
wire [255:0] v_336;
assign v_336 = ~(v_319 & data_i[1536 +: 256]);
wire [255:0] v_338;
assign v_338 = ~(v_319 & data_i[2560 +: 256]);
wire [255:0] v_340;
wire [255:0] k1_57 = use_fixed ? {256{fixed_i[114]}} : ((v_319 & {256{init_i[231]}}) | (~v_319 & {256{init_i[229]}}));
wire [255:0] k2_57 = use_fixed ? {256{fixed_i[115]}} : ((v_319 & {256{init_i[230]}}) | (~v_319 & {256{init_i[228]}}));
assign v_340 = (~k1_57 & ~v_319) |
                (~k1_57 & data_i[3584 +: 256])  |
                (k2_57 & v_319 & ~data_i[3584 +: 256]);
wire [255:0] v_342;
wire [255:0] k1_46 = use_fixed ? {256{fixed_i[92]}} : ((v_319 & {256{init_i[187]}}) | (~v_319 & {256{init_i[185]}}));
wire [255:0] k2_46 = use_fixed ? {256{fixed_i[93]}} : ((v_319 & {256{init_i[186]}}) | (~v_319 & {256{init_i[184]}}));
assign v_342 = (~k1_46 & ~v_319) |
                (~k1_46 & data_i[4608 +: 256])  |
                (k2_46 & v_319 & ~data_i[4608 +: 256]);
wire [255:0] v_344;
wire [255:0] k1_28 = use_fixed ? {256{fixed_i[56]}} : ((v_319 & {256{init_i[115]}}) | (~v_319 & {256{init_i[113]}}));
wire [255:0] k2_28 = use_fixed ? {256{fixed_i[57]}} : ((v_319 & {256{init_i[114]}}) | (~v_319 & {256{init_i[112]}}));
assign v_344 = (~k1_28 & ~v_319) |
                (~k1_28 & data_i[5632 +: 256])  |
                (k2_28 & v_319 & ~data_i[5632 +: 256]);
wire [255:0] v_345;
assign v_345 = ~(v_319 & data_i[6656 +: 256]);
wire [255:0] v_346;
assign v_346 = ~(v_319 & data_i[7680 +: 256]);
wire [255:0] v_347;
wire [255:0] k1_62 = use_fixed ? {256{fixed_i[124]}} : ((v_319 & {256{init_i[251]}}) | (~v_319 & {256{init_i[249]}}));
wire [255:0] k2_62 = use_fixed ? {256{fixed_i[125]}} : ((v_319 & {256{init_i[250]}}) | (~v_319 & {256{init_i[248]}}));
assign v_347 = (~k1_62 & ~v_319) |
                (~k1_62 & data_i[8704 +: 256])  |
                (k2_62 & v_319 & ~data_i[8704 +: 256]);
wire [255:0] v_348;
assign v_348 = ~(v_330 & v_300);
wire [255:0] v_349;
wire [255:0] k1_25 = use_fixed ? {256{fixed_i[50]}} : ((v_331 & {256{init_i[103]}}) | (~v_331 & {256{init_i[101]}}));
wire [255:0] k2_25 = use_fixed ? {256{fixed_i[51]}} : ((v_331 & {256{init_i[102]}}) | (~v_331 & {256{init_i[100]}}));
assign v_349 = (~k1_25 & ~v_331) |
                (~k1_25 & v_301)  |
                (k2_25 & v_331 & ~v_301);
wire [255:0] v_350;
assign v_350 = ~(v_332 & v_302);
wire [255:0] v_351;
assign v_351 = ~(v_333 & v_303);
wire [255:0] v_352;
wire [255:0] k1_6 = use_fixed ? {256{fixed_i[12]}} : ((v_335 & {256{init_i[27]}}) | (~v_335 & {256{init_i[25]}}));
wire [255:0] k2_6 = use_fixed ? {256{fixed_i[13]}} : ((v_335 & {256{init_i[26]}}) | (~v_335 & {256{init_i[24]}}));
assign v_352 = (~k1_6 & ~v_335) |
                (~k1_6 & v_304)  |
                (k2_6 & v_335 & ~v_304);
wire [255:0] v_353;
wire [255:0] k1_3 = use_fixed ? {256{fixed_i[6]}} : ((v_337 & {256{init_i[15]}}) | (~v_337 & {256{init_i[13]}}));
wire [255:0] k2_3 = use_fixed ? {256{fixed_i[7]}} : ((v_337 & {256{init_i[14]}}) | (~v_337 & {256{init_i[12]}}));
assign v_353 = (~k1_3 & ~v_337) |
                (~k1_3 & v_305)  |
                (k2_3 & v_337 & ~v_305);
wire [255:0] v_354;
assign v_354 = ~(v_339 & v_306);
wire [255:0] v_355;
wire [255:0] k1_54 = use_fixed ? {256{fixed_i[108]}} : ((v_341 & {256{init_i[219]}}) | (~v_341 & {256{init_i[217]}}));
wire [255:0] k2_54 = use_fixed ? {256{fixed_i[109]}} : ((v_341 & {256{init_i[218]}}) | (~v_341 & {256{init_i[216]}}));
assign v_355 = (~k1_54 & ~v_341) |
                (~k1_54 & v_307)  |
                (k2_54 & v_341 & ~v_307);
wire [255:0] v_356;
wire [255:0] k1_59 = use_fixed ? {256{fixed_i[118]}} : ((v_343 & {256{init_i[239]}}) | (~v_343 & {256{init_i[237]}}));
wire [255:0] k2_59 = use_fixed ? {256{fixed_i[119]}} : ((v_343 & {256{init_i[238]}}) | (~v_343 & {256{init_i[236]}}));
assign v_356 = (~k1_59 & ~v_343) |
                (~k1_59 & v_308)  |
                (k2_59 & v_343 & ~v_308);
wire [255:0] v_357;
assign v_357 = (v_348 & v_349 & v_350 & v_351 & v_352 & v_353 & v_354 & v_355 & v_356);
wire [255:0] v_360;
assign v_360 = ~v_357;
wire [255:0] v_370;
assign v_370 = ~v_357;
wire [255:0] v_371;
assign v_371 = ~(data_i[1024 +: 256] & v_360);
wire [255:0] v_372;
wire [255:0] k1_51 = use_fixed ? {256{fixed_i[102]}} : ((v_360 & {256{init_i[207]}}) | (~v_360 & {256{init_i[205]}}));
wire [255:0] k2_51 = use_fixed ? {256{fixed_i[103]}} : ((v_360 & {256{init_i[206]}}) | (~v_360 & {256{init_i[204]}}));
assign v_372 = (~k1_51 & ~v_360) |
                (~k1_51 & data_i[2048 +: 256])  |
                (k2_51 & v_360 & ~data_i[2048 +: 256]);
wire [255:0] v_373;
assign v_373 = ~(v_360 & data_i[3072 +: 256]);
wire [255:0] v_374;
assign v_374 = ~(v_360 & data_i[4096 +: 256]);
wire [255:0] v_375;
assign v_375 = ~(v_360 & data_i[5120 +: 256]);
wire [255:0] v_376;
wire [255:0] k1_18 = use_fixed ? {256{fixed_i[36]}} : ((v_360 & {256{init_i[75]}}) | (~v_360 & {256{init_i[73]}}));
wire [255:0] k2_18 = use_fixed ? {256{fixed_i[37]}} : ((v_360 & {256{init_i[74]}}) | (~v_360 & {256{init_i[72]}}));
assign v_376 = (~k1_18 & ~v_360) |
                (~k1_18 & data_i[6144 +: 256])  |
                (k2_18 & v_360 & ~data_i[6144 +: 256]);
wire [255:0] v_377;
assign v_377 = ~(v_360 & data_i[7168 +: 256]);
wire [255:0] v_378;
wire [255:0] k1_19 = use_fixed ? {256{fixed_i[38]}} : ((v_360 & {256{init_i[79]}}) | (~v_360 & {256{init_i[77]}}));
wire [255:0] k2_19 = use_fixed ? {256{fixed_i[39]}} : ((v_360 & {256{init_i[78]}}) | (~v_360 & {256{init_i[76]}}));
assign v_378 = (~k1_19 & ~v_360) |
                (~k1_19 & data_i[8192 +: 256])  |
                (k2_19 & v_360 & ~data_i[8192 +: 256]);
wire [255:0] v_379;
wire [255:0] k1_16 = use_fixed ? {256{fixed_i[32]}} : ((v_360 & {256{init_i[67]}}) | (~v_360 & {256{init_i[65]}}));
wire [255:0] k2_16 = use_fixed ? {256{fixed_i[33]}} : ((v_360 & {256{init_i[66]}}) | (~v_360 & {256{init_i[64]}}));
assign v_379 = (~k1_16 & ~v_360) |
                (~k1_16 & data_i[8960 +: 256])  |
                (k2_16 & v_360 & ~data_i[8960 +: 256]);
wire [255:0] v_380;
assign v_380 = ~(data_i[256 +: 256] & v_242 & v_334 & v_371);
wire [255:0] v_381;
assign v_381 = ~(v_246 & v_336 & v_372 & data_i[1280 +: 256]);
wire [255:0] v_386;
assign v_386 = ~(v_250 & v_338 & v_373 & data_i[2304 +: 256]);
wire [255:0] v_393;
assign v_393 = ~(v_254 & v_340 & v_374 & data_i[3328 +: 256]);
wire [255:0] v_399;
assign v_399 = ~(v_255 & v_342 & v_375 & data_i[4352 +: 256]);
wire [255:0] v_404;
assign v_404 = ~(v_256 & v_344 & v_376 & data_i[5376 +: 256]);
wire [255:0] v_407;
assign v_407 = ~(v_257 & v_345 & v_377 & data_i[6400 +: 256]);
wire [255:0] v_411;
assign v_411 = ~(v_258 & v_346 & v_378 & data_i[7424 +: 256]);
wire [255:0] v_414;
assign v_414 = ~(v_259 & v_347 & v_379 & data_i[8448 +: 256]);
wire [255:0] v_415;
assign v_415 = ~v_380;
wire [255:0] v_417;
assign v_417 = ~v_393;
wire [255:0] v_418;
assign v_418 = ~v_404;
wire [255:0] v_419;
assign v_419 = ~v_407;
wire [255:0] v_420;
assign v_420 = ~v_411;
wire [255:0] v_416;
assign v_416 = (v_381 & v_386 & v_393 & v_399 & v_404 & v_407 & v_411 & v_414);
wire [255:0] v_422;
assign v_422 = ~(v_386 & v_417);
wire [255:0] v_425;
assign v_425 = ~(v_386 & v_393 & v_418 & v_399);
wire [255:0] v_428;
assign v_428 = ~(v_399 & v_393 & v_419);
wire [255:0] v_429;
assign v_429 = ~(v_386 & v_393 & v_407 & v_420);
wire [255:0] v_421;
wire [255:0] k1_42 = use_fixed ? {256{fixed_i[84]}} : ((v_415 & {256{init_i[171]}}) | (~v_415 & {256{init_i[169]}}));
wire [255:0] k2_42 = use_fixed ? {256{fixed_i[85]}} : ((v_415 & {256{init_i[170]}}) | (~v_415 & {256{init_i[168]}}));
assign v_421 = (~k1_42 & v_415) |
                (~k1_42 & ~v_416) |
                (k2_42 & ~v_415 & v_416);
wire [255:0] v_430;
assign v_430 = ~(v_381 & v_386 & v_422 & v_399);
wire [255:0] v_431;
assign v_431 = ~(v_381 & v_386 & v_425 & v_428);
wire [255:0] v_432;
assign v_432 = ~(v_381 & v_422 & v_425 & v_429);
assign data_o[0 +: 256] = v_223;
assign data_o[256 +: 256] = v_329;
assign data_o[512 +: 256] = v_370;
assign data_o[768 +: 256] = v_421;
assign data_o[1024 +: 256] = v_430;
assign data_o[1280 +: 256] = v_431;
assign data_o[1536 +: 256] = v_432;
endmodule
`timescale 1ns/1ps
module tb_c432_g64;
    localparam G=64, PI=36, PO=7, N=20000, L=256, M=(N+L-1)/L;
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
                2: fixed_key=128'h55555555555555555555555555555555;
                3: fixed_key=128'h8a0daff37188898388328929a07b4929;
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
        $display("PASS tb_c432_g64");
        $finish;
    end
endmodule

