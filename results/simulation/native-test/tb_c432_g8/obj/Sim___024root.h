// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Sim.h for the primary calling header

#ifndef VERILATED_SIM___024ROOT_H_
#define VERILATED_SIM___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"


class Sim__Syms;

class alignas(VL_CACHE_LINE_BYTES) Sim___024root final {
  public:

    // TRIVIALLY CONSTRUCTIBLE STATE
    ::CData/*6:0*/ tb_c432_g8__DOT__tally__Vstatic__diff;
    ::CData/*6:0*/ tb_c432_g8__DOT__correct__DOT__data_o;
    ::CData/*6:0*/ tb_c432_g8__DOT__original__DOT__data_o;
    ::CData/*6:0*/ __Vdfg_Regularize_1084;
    ::CData/*6:0*/ __Vdfg_Regularize_1085;
    ::CData/*6:0*/ __Vdfg_Regularize_1086;
    ::SData/*15:0*/ tb_c432_g8__DOT__key_value;
    ::IData/*31:0*/ tb_c432_g8__DOT__inits;
    ::IData/*31:0*/ tb_c432_g8__DOT__unnamedblk4__DOT__unnamedblk5__DOT__i;
    ::QData/*35:0*/ tb_c432_g8__DOT__x;
    ::VlUnpacked<::QData/*35:0*/, 20000> tb_c432_g8__DOT__vectors;
    ::VlUnpacked<::IData/*31:0*/, 14> tb_c432_g8__DOT__vc;
    ::VlUnpacked<::IData/*31:0*/, 14> tb_c432_g8__DOT__bc;
    ::VlUnpacked<::QData/*63:0*/, 1> __VstlTriggered;
    ::VlUnpacked<::QData/*63:0*/, 1> __VicoTriggered;
    ::VlUnpacked<::QData/*63:0*/, 1> __VactTriggered;
    ::VlUnpacked<::QData/*63:0*/, 1> __VactTriggeredAcc;
    ::VlUnpacked<::QData/*63:0*/, 1> __VnbaTriggered;

    // NOT TRIVIALLY CONSTRUCTIBLE STATE
    union {
        struct {
            ::std::string tb_c432_g8__DOT__vector_path;
            ::std::string tb_c432_g8__DOT__wave_path;
            ::VlDelayScheduler __VdlySched;
        } __Vnontrivs;
    };

    // INTERNAL VARIABLES
    Sim__Syms* vlSymsp;
    const char* vlNamep;

    // CONSTRUCTORS
    Sim___024root(Sim__Syms* symsp, const char* namep);
    ~Sim___024root();
    VL_UNCOPYABLE(Sim___024root);
    VL_UNMOVABLE(Sim___024root);

    // INTERNAL METHODS
};


#endif  // guard
