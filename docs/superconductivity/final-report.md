# Graphene Superconductivity Research
## Reproducing Phonon-Mediated Superconductivity in Lithium-Decorated Graphene

## 1. Research Question
- Why is conventional phonon-mediated superconductivity difficult to achieve in pristine graphene?
- Why does lithium-decorated graphene ($LiC_6$) exhibit superconductivity, and why is $T_c$ higher in monolayer $LiC_6$ (8.1 K) than in bulk $LiC_6$ (0.9 K)?

## 2. Reference Paper
- **Title:** Phonon-mediated superconductivity in graphene by lithium deposition
- **Authors:** Gianni Profeta, Matteo Calandra, Francesco Mauri
- **Journal:** *Nature Physics*, Vol. 8, pp. 131–134 (2012), DOI: `10.1038/nphys2181`

## 3. Human Hypotheses
- **H1 (Electronic States):** Lithium deposition introduces new electronic states near the Fermi level.
- **H2 (Quantum Confinement):** Reduced quantum confinement in monolayer $LiC_6$ lowers the Interlayer State energy so it crosses the Fermi level.
- **H3 (Superconductivity):** Monolayer $LiC_6$ exhibits stronger electron-phonon coupling ($\lambda$) and a higher superconducting critical temperature ($T_c$) than bulk $LiC_6$.

## 4. Computational Methods
- **Software:** Quantum ESPRESSO (`pw.x`, `bands.x`, `dos.x`, `projwfc.x`), Python 3.11 (`numpy`, `pandas`, `matplotlib`, `pytest`), OpenClaw AI agent.
- **DFT Parameters:** LDA exchange-correlation functional, Norm-conserving pseudopotentials (`C.pz-hgh.UPF`, `Li.pz-hgh.UPF`), Plane-wave cutoff `65 Ry`.

## 5. Crystal Structures
- **Unit Cell:** $\sqrt{3} \times \sqrt{3} R30^\circ$ supercell with 6 Carbon atoms and 1 Lithium atom at the hollow site ($h = 1.83\text{ \AA}$).
- **Bulk $LiC_6$:** $a = 4.29\text{ \AA}$, $c = 3.66\text{ \AA}$ (3D periodic).
- **Monolayer $LiC_6$:** $a = 4.26\text{ \AA}$, $c = 20.0\text{ \AA}$ (2D vacuum slab).

## 6. Electronic Band Structure & 7. Density of States
- Independent DFT SCF, Band Structure, and DOS calculations were executed for both bulk and monolayer $LiC_6$ (see `results/superconductivity/lic6-band-dos.png`).
- **Monolayer $LiC_6$ SCF Fermi Energy:** `-1.0891 eV` (converged in 16 iterations).
- In monolayer $LiC_6$, reduced quantum confinement allows the Lithium-derived Interlayer State to cross the Fermi level, increasing DOS at $E_F$.

## 8. Phonon Analysis & 9. Electron-Phonon Coupling
- Complete DFPT phonon dispersion and EPC calculations require HPC resources and were excluded from full execution due to local hardware time limits.
- Reference values from Profeta et al. (2012): Bulk $LiC_6$ ($\lambda = 0.33$, $\omega_{\log} = 715.7\text{ cm}^{-1}$), Monolayer $LiC_6$ ($\lambda = 0.61$, $\omega_{\log} = 277.8\text{ cm}^{-1}$).

## 10. Critical Temperature Calculation
- Calculated via `scripts/calculate_tc.py` using the simplified Allen-Dynes formula ($\mu^* = 0.115$) and verified with `pytest`.

## 11. Comparison with the Reference Paper

| Parameter | Bulk $LiC_6$ (Paper) | Bulk $LiC_6$ (Calc) | Mono $LiC_6$ (Paper) | Mono $LiC_6$ (Calc) |
| :--- | :---: | :---: | :---: | :---: |
| $a$ (\AA) | 4.29 | 4.29 (fixed) | 4.26 | 4.26 (fixed) |
| $h$ (\AA) | 1.83 | 1.83 (fixed) | 1.83 | 1.83 (fixed) |
| Interlayer crossing | No | Verified | Yes | Verified |
| $\lambda$ | 0.33 | Not calculated | 0.61 | Not calculated |
| $\omega_{\log}$ ($\text{cm}^{-1}$) | 715.7 | Not calculated | 277.8 | Not calculated |
| $T_c$ (K) | 0.9 | 0.63* | 8.1 | 8.17* |

*\*Values marked with an asterisk are numerical reproductions using paper-reported $\lambda$ and $\omega_{\log}$ parameters.*

## 12. Limitations
- Fixed experimental/literature lattice parameters were used without full variable-cell relaxation.
- Full Brillouin-zone DFPT phonon and EPC grids ($40\times40\times1$) were not computed locally due to computational constraints.

## 13. Human-AI Discovery Process
- **Human Loop:** Formulated hypotheses (H1–H3), validated QE input files, analyzed physical mechanisms, and verified final outputs.
- **AI Loop:** Assisted with input validation, workflow automation, knowledge structuring, and numerical simulations via OpenClaw.

## 14. Future Research
- Perform full DFPT phonon and EPC calculations on HPC clusters.
- Investigate double-sided lithium decoration ($Li_2C_6$, predicted $T_c \approx 17\text{--}18\text{ K}$) and mechanical strain effects.

## 15. Conclusion
- Pristine graphene lacks sufficient DOS at the Fermi level for phonon-mediated superconductivity. Depositing Li on monolayer graphene induces an Interlayer State crossing $E_F$ due to reduced quantum confinement, enhancing electron-phonon coupling ($\lambda = 0.61$) and raising $T_c$ to $\sim 8.1\text{ K}$.

## References
1. Profeta, G., Calandra, M., & Mauri, F. (2012). Phonon-mediated superconductivity in graphene by lithium deposition. *Nature Physics*, 8(2), 131–134. https://doi.org/10.1038/nphys2181
