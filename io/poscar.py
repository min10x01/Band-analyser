"""
This module provides functionality for reading and writing POSCAR/CONTCAR files using ASE module and extracting
the lattice, atomic positions(cartesian/fractional) and the chemical symbols of the species
"""
def read_poscar(path) -> dict:
    import numpy as np
    from ase import Atoms
    from ase.io import read, write

    structure = read("POSCAR")

    getcell = structure.get_cell()
    lattice = getcell.round(3)

    cartesian = structure.get_positions()
    fractional = structure.get_scaled_positions()
    symbols = list(structure.symbols.indices())

    return{
        "lattice": lattice,
        "reciprocal_lattice": 2 * np.pi * np.linalg.inv(lattice).T,
        "cartesian_coord": cartesian,
        "frac_coord": fractional,
        "ion_symbols": symbols,
    }
