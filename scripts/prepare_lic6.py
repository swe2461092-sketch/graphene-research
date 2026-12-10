from pathlib import Path
from math import sqrt

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"

CARBON = [
    (1/3, 0.0),
    (1/3, 1/3),
    (0.0, 1/3),
    (2/3, 0.0),
    (2/3, 2/3),
    (0.0, 2/3),
]

def prepare(name, a, c, h, scf_grid, dos_grid):
    folder = BASE / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "tmp").mkdir(exist_ok=True)

    z_c = 0.5
    z_li = (z_c + h / c) % 1.0

    positions = "".join(
        f"  C  {x:.10f}  {y:.10f}  {z_c:.10f}\n"
        for x, y in CARBON
    )
    positions += f"  Li 0.0000000000  0.0000000000  {z_li:.10f}\n"

    # 1. scf.in
    scf_txt = f"""&CONTROL
  calculation = 'scf',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
  tprnfor = .true.,
  tstress = .true.,
/
&SYSTEM
  ibrav = 4,
  a = {a:.6f},
  c = {c:.6f},
  nat = 7,
  ntyp = 2,
  ecutwfc = 65.0,
  ecutrho = 260.0,
  occupations = 'smearing',
  smearing = 'mp',
  degauss = 0.02,
/
&ELECTRONS
  conv_thr = 1.0d-8,
  mixing_beta = 0.7,
/
ATOMIC_SPECIES
  C  12.011  C.pz-hgh.UPF
  Li  6.940  Li.pz-hgh.UPF
ATOMIC_POSITIONS {{crystal}}
{positions}K_POINTS {{automatic}}
  {scf_grid[0]} {scf_grid[1]} {scf_grid[2]} 0 0 0
"""
    (folder / "scf.in").write_text(scf_txt)

    # 2. bands.in (Gamma - M - K - Gamma)
    bands_txt = f"""&CONTROL
  calculation = 'bands',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
/
&SYSTEM
  ibrav = 4,
  a = {a:.6f},
  c = {c:.6f},
  nat = 7,
  ntyp = 2,
  ecutwfc = 65.0,
  ecutrho = 260.0,
  nbnd = 24,
  occupations = 'smearing',
  smearing = 'mp',
  degauss = 0.02,
/
&ELECTRONS
  conv_thr = 1.0d-8,
/
ATOMIC_SPECIES
  C  12.011  C.pz-hgh.UPF
  Li  6.940  Li.pz-hgh.UPF
ATOMIC_POSITIONS {{crystal}}
{positions}K_POINTS {{crystal_b}}
4
  0.000000  0.000000  0.000000  30
  0.500000  0.000000  0.000000  30
  0.333333  0.333333  0.000000  30
  0.000000  0.000000  0.000000  1
"""
    (folder / "bands.in").write_text(bands_txt)

    # 3. bands_pp.in
    bands_pp_txt = """&BANDS
  prefix = 'lic6',
  outdir = './tmp',
  filband = 'lic6.bands.dat',
/
"""
    (folder / "bands_pp.in").write_text(bands_pp_txt)

    # 4. nscf.in
    nscf_txt = f"""&CONTROL
  calculation = 'nscf',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
/
&SYSTEM
  ibrav = 4,
  a = {a:.6f},
  c = {c:.6f},
  nat = 7,
  ntyp = 2,
  ecutwfc = 65.0,
  ecutrho = 260.0,
  nbnd = 24,
  occupations = 'tetrahedra',
/
&ELECTRONS
  conv_thr = 1.0d-8,
/
ATOMIC_SPECIES
  C  12.011  C.pz-hgh.UPF
  Li  6.940  Li.pz-hgh.UPF
ATOMIC_POSITIONS {{crystal}}
{positions}K_POINTS {{automatic}}
  {dos_grid[0]} {dos_grid[1]} {dos_grid[2]} 0 0 0
"""
    (folder / "nscf.in").write_text(nscf_txt)

    # 5. dos.in
    dos_txt = """&DOS
  prefix = 'lic6',
  outdir = './tmp',
  fildos = 'lic6.dos.dat',
  DeltaE = 0.05,
/
"""
    (folder / "dos.in").write_text(dos_txt)
    print(f"Prepared: {folder}")

if __name__ == "__main__":
    # Bulk LiC6: a=4.29 A, c=3.66 A, h=1.83 A
    prepare("bulk-lic6", a=4.29, c=3.66, h=1.83, scf_grid=(12, 12, 10), dos_grid=(24, 24, 20))
    # Monolayer LiC6: a=4.26 A, c=20.0 A (vacuum), h=1.83 A
    prepare("mono-lic6", a=4.26, c=20.0, h=1.83, scf_grid=(14, 14, 1), dos_grid=(28, 28, 1))
