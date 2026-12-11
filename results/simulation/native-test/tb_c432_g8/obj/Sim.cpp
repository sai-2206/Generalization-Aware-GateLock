// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Sim__pch.h"

//============================================================
// Constructors

Sim::Sim(VerilatedContext* _vcontextp__, const char* _vcname__)
    : Sim{_vcontextp__, _vcname__, true} {}

Sim::Sim(VerilatedContext* _vcontextp__, const char* _vcname__, bool _vcisRoot__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Sim__Syms(contextp(), this, _vcname__, _vcisRoot__)}
    , m_evalLoop{*this, /*convergeLimit:*/ 10000}
    , rootp{&(vlSymsp->vlInst.TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Sim::Sim(const char* _vcname__)
    : Sim(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Sim::~Sim() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Sim___024root___eval_debug_assertions(Sim___024root* vlSelf);
#endif  // VL_DEBUG
VL_ATTR_COLD void Sim___024root___eval_static(Sim___024root* vlSelf);
void Sim___024root___eval_initial(Sim___024root* vlSelf);
VL_ATTR_COLD bool Sim___024root___eval_stl(Sim___024root* vlSelf, ::CData/*0:0*/ firstIteration);
void Sim___024root___eval_sample(Sim___024root* vlSelf);
bool Sim___024root___eval_ico(Sim___024root* vlSelf, ::CData/*0:0*/ firstIteration);
bool Sim___024root___eval_act(Sim___024root* vlSelf);
bool Sim___024root___eval_inact(Sim___024root* vlSelf);
bool Sim___024root___eval_nba(Sim___024root* vlSelf);
bool Sim___024root___eval_obs(Sim___024root* vlSelf);
bool Sim___024root___eval_react(Sim___024root* vlSelf);
void Sim___024root___eval_postponed(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_final(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__stl(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__ico(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__act(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__nba(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__obs(Sim___024root* vlSelf);
VL_ATTR_COLD void Sim___024root___eval_dump_triggers__react(Sim___024root* vlSelf);

void Sim::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Sim::eval_step\n"); );
    m_evalLoop.eval();
}

void Sim::evalBegin() {
#ifdef VL_DEBUG
    // Debug assertions
    Sim___024root___eval_debug_assertions(&(vlSymsp->vlInst.TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
}

void Sim::evalEnd() {
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
    vlSymsp->vlInst.TOP.__Vnontrivs.__VdlySched.cleanupForevered();
}

void Sim::evalStatic() {
    Sim___024root___eval_static(&(vlSymsp->vlInst.TOP));
}

void Sim::evalInitial() {
    Sim___024root___eval_initial(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalStl(bool firstIteration) {
    return Sim___024root___eval_stl(&(vlSymsp->vlInst.TOP), firstIteration);
}

void Sim::evalSample() {
    Sim___024root___eval_sample(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalIco(bool firstIteration) {
    return Sim___024root___eval_ico(&(vlSymsp->vlInst.TOP), firstIteration);
}

bool Sim::evalAct() {
    return Sim___024root___eval_act(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalInact() {
    return Sim___024root___eval_inact(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalNba() {
    return Sim___024root___eval_nba(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalObs() {
    return Sim___024root___eval_obs(&(vlSymsp->vlInst.TOP));
}

bool Sim::evalReact() {
    return Sim___024root___eval_react(&(vlSymsp->vlInst.TOP));
}

void Sim::evalPostponed() {
    Sim___024root___eval_postponed(&(vlSymsp->vlInst.TOP));
}

void Sim::evalFinal() {
    Sim___024root___eval_final(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersStl() {
    Sim___024root___eval_dump_triggers__stl(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersIco() {
    Sim___024root___eval_dump_triggers__ico(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersAct() {
    Sim___024root___eval_dump_triggers__act(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersNba() {
    Sim___024root___eval_dump_triggers__nba(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersObs() {
    Sim___024root___eval_dump_triggers__obs(&(vlSymsp->vlInst.TOP));
}

VL_ATTR_COLD void Sim::dumpTriggersReact() {
    Sim___024root___eval_dump_triggers__react(&(vlSymsp->vlInst.TOP));
}

//============================================================
// Events and timing
bool Sim::eventsPending() { return !vlSymsp->vlInst.TOP.__Vnontrivs.__VdlySched.empty() && !contextp()->gotFinish(); }

uint64_t Sim::nextTimeSlot() { return vlSymsp->vlInst.TOP.__Vnontrivs.__VdlySched.nextTimeSlot(); }

//============================================================
// Utilities

const char* Sim::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

VL_ATTR_COLD void Sim::final() {
    contextp()->executingFinal(true);
    evalFinal();
    contextp()->executingFinal(false);
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Sim::hierName() const { return vlSymsp->name(); }
const char* Sim::modelName() const { return "Sim"; }
unsigned Sim::threads() const { return 1; }
void Sim::prepareClone() const { contextp()->prepareClone(); }
void Sim::atClone() const {
    contextp()->threadPoolpOnClone();
}
