#!/usr/bin/env python3
"""Automata zoo — DFA, NFA, PDA simulators."""
import sys

class DFA:
    def __init__(self, states, alphabet, transitions, start, accept):
        self.states, self.alpha, self.trans = states, alphabet, transitions
        self.start, self.accept = start, accept
    def run(self, input_str):
        state = self.start
        for c in input_str:
            key = (state, c)
            if key not in self.trans: return False
            state = self.trans[key]
        return state in self.accept

class NFA:
    def __init__(self, states, alphabet, transitions, start, accept):
        self.states, self.alpha, self.trans = states, alphabet, transitions
        self.start, self.accept = start, accept
    def run(self, input_str):
        current = self._epsilon_closure({self.start})
        for c in input_str:
            next_states = set()
            for s in current:
                next_states |= self.trans.get((s, c), set())
            current = self._epsilon_closure(next_states)
        return bool(current & self.accept)
    def _epsilon_closure(self, states):
        stack = list(states); closure = set(states)
        while stack:
            s = stack.pop()
            for ns in self.trans.get((s, ""), set()):
                if ns not in closure: closure.add(ns); stack.append(ns)
        return closure

EXAMPLES = {
    "even_binary": DFA({"q0","q1"}, {"0","1"}, {("q0","0"):"q0",("q0","1"):"q1",("q1","0"):"q0",("q1","1"):"q1"}, "q0", {"q0"}),
    "ends_01": DFA({"q0","q1","q2"}, {"0","1"}, {("q0","0"):"q1",("q0","1"):"q0",("q1","0"):"q1",("q1","1"):"q2",("q2","0"):"q1",("q2","1"):"q0"}, "q0", {"q2"}),
}

def cli():
    if len(sys.argv) < 2:
        print("Usage: automata_zoo <example> <input>"); print(f"  Examples: {list(EXAMPLES.keys())}"); sys.exit(1)
    name, inp = sys.argv[1], sys.argv[2] if len(sys.argv)>2 else ""
    if name not in EXAMPLES: print(f"Unknown: {name}"); sys.exit(1)
    result = EXAMPLES[name].run(inp)
    print(f"DFA '{name}' on '{inp}': {'ACCEPT' if result else 'REJECT'}")

if __name__ == "__main__": cli()
