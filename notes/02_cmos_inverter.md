# Learnings from the CMOS Inverter

### ## Conceptual Understanding
* I learned that a CMOS inverter works by using two transistors as **complementary switches**.
* The **PMOS** transistor acts as a **pull-up network**, connecting the output to VDD when the input is low.
* The **NMOS** transistor acts as a **pull-down network**, connecting the output to ground when the input is high.
* This complementary action makes the circuit very power-efficient and ensures the output is a clean inverse of the input.

### ## Practical Skills in LTspice
* The output must be taken from the **common drain connection** of the two transistors.
* Transistors require **`.MODEL` directives** to define their behavior, and the components must be renamed to link to those models.
