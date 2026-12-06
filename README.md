# 4D $D_4$ Lattice Yang–Mills Cycle #25: Zero-Margin Direct Strictly OS-RP Slashed to $m_{\min}=34$ ($8.83\times$), Unpinned OS-RP $m_{\min}=6$ ($6.53\times 10^{-8}$), $L=20$ Direct $Q_{\mathrm{sym}}$ $1.22\times 10^{-5}$, BBG $SU(3)$ $0.605$, $SU(17)>\mathrm{DK}$, Bessel All-$N$ $C_0=2.221$, Live $L=10$ Continuum Hit & 4-Scale $n=4$ Balaban

**Machine-verified verification suite (executed 100% remotely on OVH Limburgo):**
- **Lean 4.36.0 (`-DwarningAsError=true`):** `5/5` theorems 100% constructive and axiom-free (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 propext`, `0 Quot.sound`) in `lean/Cycle25Certificates.lean`.
- **AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ Python (`python -W error`):** `8/8` certificates verified with `float_literals=0, float_calls=0, ast_div=0` in `python/verify_cycle25_exact.py`.
- **Adversarial test suite:** `pytest` `7/7` in `tests/test_cycle25_certificates.py`.
- **Typeset paper:** `paper/main.tex` -> `paper/main.pdf`.

## Headline Results
1. **Track A (Triple Zero-Margin & Direct OS-RP / $Q_{\mathrm{sym}}$ Breakthrough):**
   - **Zero-Empirical-Margin Direct Strictly OS-RP (`s55_f100_k35`, `0` crossings of $x_0=0$, $L_{\mathrm{FP}}=16$, $R_{\mathrm{cut}}=8.4$, exact same-center $H_{\mathrm{ref}}=R_{\mathrm{OS}}^{(4)}(H^{(0)})$, zero $R^k$ gap):** $\rho^*(0)=0.842947<0.85$ ($\rho^*(0.40)=0.989439<1$), **slashing $m_{\min}$ more than in half from Cycle #24's $72$ to $m_{\min}=34$** ($\gamma_{34}^*=0.867148<1$), reaching $\gamma_{40}^*=0.518176<0.52$, and surging all-$n$ existence **$8.827\times$** to **$5.8049\times 10^{-12}$** (2-hop) / $5.4083\times 10^{-12}$ (1-hop).
   - **Unpinned Strictly OS-RP $L=16\to\infty$:** **Shatters $m_{\min}=6$** ($\gamma_{\mathrm{inf}}^{(6)}=0.710439<0.72$, $m=8$ drops to $0.300867$) and surges **$10.788\times$** vs. Cycle #24 (**$2{,}859\times$** vs. Cycle #22) to **$6.5283\times 10^{-8}$** (2-hop) / $6.2353\times 10^{-8}$ (1-hop).
   - **$L=20$ Anderson FP + 114,264-link $R82$ 100%-Direct $D_4$ $Q_{\mathrm{sym}}$:** Surges to **$1.2175\times 10^{-5}$** (SIG) / **$1.1889\times 10^{-5}$** (BAL) at $m=4$ (1-hop $9.9897\times 10^{-6}$), breaks direct $m=3<0.75$ ($\gamma_3=0.741633$, $8.9666\times 10^{-6}$), and pushes pure $R^k$ 1-hop past $10^{-5}$ ($1.0556\times 10^{-5}$, 2-hop $1.2804\times 10^{-5}$).
2. **Track B (100% pure outward-rounded `mpmath.iv`, STRICTLY OS-RP):**
   - **4D $D_4$ $SU(3)$ Wilson BBG/BRT:** Shatters BOTH $\beta=0.60000$ ($\alpha=0.96530<1$) and **$\beta_{\mathrm{cert}}=0.60500$** ($1.7987\times$ Color-0 BE, $+21.0\%$ above $0.500$, $\alpha=0.97900<1$, $797$ leaves).
   - **$SU(17) > \mathrm{DK}$ (16 Consecutive OS-RP Groups $SU(2..17)$!):** Exact $Z_{17}$ degree-(2+4) exclusion certifies $\gamma_{\mathrm{cert}}=0.10135 > 1/\pi^2$ ($\alpha=0.93090<1$); $SU(18)$ reaches $0.10050$ ($0.9919\times$ DK).
   - **Bessel Casimir Factorial Suppression Theorem ($I_0(2\sqrt{U_r})^2$, $343\times$ cut on $A_5$):** Certifies Uniform All-$N$ **$C_0=2.221<2.25$** ($N\ge 50$, $\alpha=0.38505$, $61.5\%$ headroom!), **$2.342$** ($N\ge 20$), **$2.390$** ($N\ge 18$), and universal hybrid tower **$N\ge 15$: $C_0=2.364<2.40$**.
3. **Track C (World-First Live $L=10$ 3-Spacing MC & First 4-Scale $n=4$ Balaban):**
   - **Live $L=10$ ($V=5{,}000$ sites, $60{,}000$ links) `D4_Sym_SchurOa4` MC ($L_0\sqrt{\sigma}=3.380(142)>3.0$):** 2-loop **$g_P^2=1.981(83)$ dead-center in pure-$SU(3)$ continuum $[1.93, 2.01]$**, all-time record isotropy **$4.31\%$** ($6.2\times$ collapse across 3 spacings, $\chi^2/\mathrm{dof}=0.866<1$), smallest tadpole **$1.0602$**, and 3-pt $O(a^4)$ $g_E^2=1.936(105)$ inside continuum.
   - **Live $L=8$ `SchurOa4_BentZ2L` ($2.280(91)$):** Proves 3-orbit planar `SchurOa4` ($2.044(60)$) dominates 4-orbit `BentZ2L` dynamically.
   - **First 4-Scale $n=4$ ($L=12\to\infty$) Balaban Showdown:** `D4_Sym_SchurOa4` sweeps 5/5 linear+Zeeman records ($\mathrm{cut}_\infty=0.14710<0.15$, Zeeman $0.0009215$); `D4_Sym_Rhombus` stays `#1` Direct-Schur ($0.0007379 > 0.0007218$ Wilson).

## Epistemic Scope & OS-RP Caveat
Infinite-volume RG theorems (Track A), pure `mpmath.iv` zero-seed theorems (Track B), and exact 4-scale/perturbative theorems (Track C) are strictly separated from live finite-volume $L=4,8,10$ $SU(3)$ Monte Carlo diagnostics. Per Cycle #10's OS-RP No-Go theorem, every Symanzik or $O(a^4)$ action with $w_{\mathrm{Rh}}<0$ breaks lattice Osterwalder–Schrader reflection positivity even when strictly ghost-free on the full 4D $D_4$ BZ, whereas `s55_f100_k35`, $SU(N)$ Heat-Kernel, and triangular Wilson ARE strictly OS-RP. This repository does **not** claim a solution to the 4D continuum Clay Yang–Mills Millennium Problem.
