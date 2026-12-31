import os
import numpy as np
import requests
import pyvista as pv


# -----------------------------------------------------------
# 1. DATA LOADING
# -----------------------------------------------------------
def download_1ubq():
    """Downloads 1UBQ PDB file if not present."""
    filename = "1ubq.pdb"
    if not os.path.exists(filename):
        print("Downloading 1UBQ...")
        url = "https://files.rcsb.org/download/1UBQ.pdb"
        r = requests.get(url)
        with open(filename, "wb") as f:
            f.write(r.content)
    return filename


def download_pdb_protein(name="1ubq"):
    """Downloads protein from protein data bank file if not present."""
    filename = f"{name}.pdb"
    if not os.path.exists(filename):
        print(f"Downloading {name.upper()}...")
        url = f"https://files.rcsb.org/download/{name.upper()}.pdb"
        r = requests.get(url)
        with open(filename, "wb") as f:
            f.write(r.content)
    return filename


def parse_pdb_atoms(filename):
    """
    Parses PDB to get coordinates and assigns atomic radii (sigma_k).
    """
    coords = []
    radii = []
    vdw_radii = {"C": 1.7, "N": 1.55, "O": 1.52, "S": 1.8, "H": 1.1, "Se": 1.9}

    with open(filename, "r") as f:
        for line in f:
            if line.startswith("ATOM"):
                x = float(line[30:38])
                y = float(line[38:46])
                z = float(line[46:54])
                element = line[76:78].strip()

                coords.append([x, y, z])
                radii.append(vdw_radii.get(element, 1.7))

    return np.array(coords), np.array(radii)


def compute_dmasif_surface(
    coords, radii, resolution=1.0, padding=5.0, level_set_radius=1.05
):
    """
    Computes the Level Set surface using the exact dMaSIF SDF formula.

    SDF(x) = - sigma(x) * log( sum( exp( -|x - a_k| / sigma_k ) ) )

    Where sigma(x) is the weighted average of radii.
    """
    print(f"Generating dMaSIF surface from {len(coords)} atoms...")

    # --- A. Setup Voxel Grid ---
    min_box = coords.min(axis=0) - padding
    max_box = coords.max(axis=0) + padding

    # Calculate dimensions ensuring integer number of steps
    dims = np.ceil((max_box - min_box) / resolution).astype(int)

    # Create coordinate arrays
    x = np.linspace(min_box[0], min_box[0] + (dims[0] - 1) * resolution, dims[0])
    y = np.linspace(min_box[1], min_box[1] + (dims[1] - 1) * resolution, dims[1])
    z = np.linspace(min_box[2], min_box[2] + (dims[2] - 1) * resolution, dims[2])

    # Create grid points (Using 'ij' indexing for meshgrid then flattening F-order for VTK)
    grid_x, grid_y, grid_z = np.meshgrid(x, y, z, indexing="ij")

    # Shape: (N_voxels, 3)
    grid_points = np.vstack(
        [grid_x.ravel(order="F"), grid_y.ravel(order="F"), grid_z.ravel(order="F")]
    ).T

    n_voxels = len(grid_points)
    print(f"Grid size: {dims} -> {n_voxels} voxels")

    # --- B. Compute Potential Field (Accumulation) ---
    # We need two accumulators:
    # 1. sum_term: sum( exp(-d/sigma_k) )
    # 2. sum_term_sigma: sum( exp(-d/sigma_k) * sigma_k )

    sum_term = np.zeros(n_voxels)
    sum_term_sigma = np.zeros(n_voxels)

    # Optimization: Chunking could be used here for massive grids,
    # but for 1UBQ (1M voxels), looping over atoms is memory safe.

    for i, atom_pos in enumerate(coords):
        r_k = radii[i]

        # Calculate distance from this atom to ALL grid points
        # dists shape: (N_voxels,)
        dists = np.linalg.norm(grid_points - atom_pos, axis=1)

        # The decay term from the paper: exp( - distance / radius )
        # Note: paper uses simple distance (L2 norm), not squared distance.
        term = np.exp(-dists / r_k)

        sum_term += term
        sum_term_sigma += term * r_k

    # --- C. Compute SDF and Sigma(x) ---

    # Avoid division by zero (though unlikely inside the box)
    epsilon = 1e-8

    # sigma(x) = weighted average of radii
    sigma_x = sum_term_sigma / (sum_term + epsilon)

    # SDF(x) formula (Eq 1 in dMaSIF paper)
    # The surface is defined at 0.
    # Inside protein: sum_term > 1 -> log > 0 -> SDF < 0
    # Outside protein: sum_term < 1 -> log < 0 -> SDF > 0
    sdf_values = -sigma_x * np.log(sum_term + epsilon)

    # --- D. Create PyVista Grid ---
    grid = pv.ImageData()
    grid.dimensions = dims
    grid.origin = min_box
    grid.spacing = (resolution, resolution, resolution)

    # Assign data (order='F' matches the flatten order used above)
    grid.point_data["sdf"] = sdf_values
    grid.point_data["sigma_x"] = sigma_x  # Visualizing this is interesting too

    # Extract Isosurface at 0
    print(f"Extracting isosurface at level {level_set_radius} A...")
    mesh = grid.contour(isosurfaces=[level_set_radius], scalars="sdf")

    # Cleanup mesh
    mesh = mesh.extract_surface().triangulate().clean()
    mesh.compute_normals(inplace=True)

    return mesh, grid
