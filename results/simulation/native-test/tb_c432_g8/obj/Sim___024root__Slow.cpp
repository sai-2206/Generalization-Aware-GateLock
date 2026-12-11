// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Sim.h for the primary calling header

#include "Sim__pch.h"

void Sim___024root___ctor_var_reset(Sim___024root* vlSelf);

void Sim___024root__ctor(Sim___024root* vlSelf, Sim__Syms* symsp, const char* namep) {
    vlSelf->vlSymsp = symsp;
    vlSelf->vlNamep = strdup(namep);
    // Construct members
    VL_INPLACE_CONSTRUCT(vlSelf->__Vnontrivs.tb_c432_g8__DOT__vector_path);
    VL_INPLACE_CONSTRUCT(vlSelf->__Vnontrivs.tb_c432_g8__DOT__wave_path);
    VL_INPLACE_CONSTRUCT(vlSelf->__Vnontrivs.__VdlySched, *vlSelf->vlSymsp->_vm_contextp__);
    // Reset structure values
    Sim___024root___ctor_var_reset(vlSelf);
}

Sim___024root::Sim___024root(Sim__Syms* symsp, const char* namep) {
    Sim___024root__ctor(this, symsp, namep);
}

void Sim___024root__dtor(Sim___024root* vlSelf) {
    // Destroy members
    VL_INPLACE_DESTRUCT(vlSelf->__Vnontrivs.__VdlySched);
    VL_INPLACE_DESTRUCT(vlSelf->__Vnontrivs.tb_c432_g8__DOT__wave_path);
    VL_INPLACE_DESTRUCT(vlSelf->__Vnontrivs.tb_c432_g8__DOT__vector_path);
    VL_DO_DANGLING(std::free(const_cast<char*>(vlSelf->vlNamep)), vlSelf->vlNamep);
}

Sim___024root::~Sim___024root() {
    Sim___024root__dtor(this);
}
