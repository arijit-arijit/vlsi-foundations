# Learnings from the 2-Input NAND Gate

### ## Conceptual Understanding
* I learned that a NAND gate's logic is created with a **pull-down network** of NMOS transistors in **series** and a **pull-up network** of PMOS transistors in **parallel**.
* **Series NMOS:** Both inputs must be HIGH to create a path to ground and pull the output LOW.
* **Parallel PMOS:** If any input is LOW, its corresponding PMOS turns on, creating a path to VDD and pulling the output HIGH.
* This showed me how combining transistors differently builds new logic functions beyond a simple inverter.

### ## Practical Skills in LTspice
* I learned how to build and simulate a gate with multiple inputs (`Va` and `Vb`).
* I configured two different pulse sources with staggered timings to cycle through all four input combinations (00, 01, 10, 11) in a single transient simulation.
* I successfully verified the NAND gate's **truth table** by analyzing the output waveform, confirming the output was low only when both inputs were high.
