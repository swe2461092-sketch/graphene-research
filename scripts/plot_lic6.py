from pathlib import Path
import re
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

systems = ["bulk-lic6", "mono-lic6"]
titles = ["Bulk LiC6", "Monolayer LiC6"]

fig, axes = plt.subplots(
    2, 2,
    figsize=(10, 8),
    sharey=True,
    gridspec_kw={"width_ratios": [3, 1]}
)

for i, system in enumerate(systems):
    folder = BASE / system
    output = (folder / "scf.out").read_text()
    matches = re.findall(r"the Fermi energy is\s+([-+\d.]+)", output)
    if not matches:
        raise ValueError(f"No Fermi energy: {system}")
    ef = float(matches[-1])

    # Band structure зурах
    bands_file = folder / "lic6.bands.dat.gnu"
    if bands_file.exists():
        data = np.loadtxt(bands_file)
        k = data[:, 0]
        e = data[:, 1] - ef
        axes[i, 0].scatter(k, e, s=1, color="navy")
    axes[i, 0].axhline(0, color="red", linestyle="--", linewidth=1)
    axes[i, 0].set_ylim(-5, 5)
    axes[i, 0].set_ylabel("E - Ef (eV)")
    axes[i, 0].set_title(f"{titles[i]} - Band Structure")

    # DOS зурах
    dos_file = folder / "lic6.dos.dat"
    if dos_file.exists():
        dos_data = np.loadtxt(dos_file, comments="#")
        e_dos = dos_data[:, 0] - ef
        dos_val = dos_data[:, 1]
        axes[i, 1].plot(dos_val, e_dos, color="darkgreen")
    axes[i, 1].axhline(0, color="red", linestyle="--", linewidth=1)
    axes[i, 1].set_xlabel("DOS")
    axes[i, 1].set_title("DOS")

plt.tight_layout()
out_path = RESULTS / "lic6-band-dos.png"
plt.savefig(out_path, dpi=150)
print(f"Saved: {out_path}")
