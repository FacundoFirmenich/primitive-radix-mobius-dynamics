# High-cycle reduction budget

**Scope clarification (2 December 2026).** Every strict inequality below concerns a mixed cycle, containing both T and S edges. In a monochromatic cycle the defect product is exactly 1: denominators telescope for T, and numerators telescope for S. Thus the bound with a strict `<` must not be applied with `min(m_T,m_S)=0`. The stronger base-dependent mixed-cycle bound is proved in [the strategy audit](../research/rc33/strategy-audit-20261202/prime/DINAMICA_BASES_PRIMAS_AUDITORIA_2026-12-02.md).

Let (C=(x_0,ldots,x_{m-1})subset(1/2,1)) be a directed cycle. Let (m_T,m_S) be the numbers of (T)- and (S)-edges, and let (R_C) be the product of all exact content defects on the cycle.

For a (T)-edge (x_i=p_i/q_i	o x_{i+1}=p_{i+1}/q_{i+1}) with defect (g_i), the denominator relation (q_i=g_iq_{i+1}) and highness give
[
g_i < 2,rac{p_i}{p_{i+1}}.
]
Multiplying over all (T)-edges and telescoping the complementary (S)-relations around the closed cycle yields
[
R_C < 2^{m_T}.
]
The dual numerator argument gives
[
R_C < 2^{m_S}.
]
Hence
[
oxed{R_C<2^{min(m_T,m_S)}}.
]

This is the authority for claim C006 and the cardinality-dependent defect bounds.
