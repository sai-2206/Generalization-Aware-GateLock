// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_SIM__SYMS_H_
#define VERILATED_SIM__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Sim.h"

// INCLUDE MODULE CLASSES
#include "Sim___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES) Sim__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Sim* const __Vm_modelp;
    const bool __Vm_isRoot;
    std::string __Vm_topNames[2];
    VlDeleter __Vm_deleter;
    bool& __Vm_didInit;

    // MODULE INSTANCE STATE
    union {
        struct {
            Sim___024root                  TOP;
        } vlInst;
    };

    // CONSTRUCTORS
    Sim__Syms(VerilatedContext* contextp, Sim* modelp, const char* namep, bool isRoot);
    ~Sim__Syms();

    // METHODS
    const char* name() const { return vlInst.TOP.vlNamep; }
};

#endif  // guard
