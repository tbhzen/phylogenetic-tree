# construct a phylogenetic tree from a distance matrix
from Bio.Phylo.TreeConstruction import DistanceTreeConstructor, DistanceMatrix
from Bio import Phylo
import matplotlib.pyplot as plt

_main_ = __name__ == "__main__"
if _main_:
    # Species to plot
    names = ["E.fulvus", "E.macaco", "E.rufus", "E.rufifrons"]
    # Distances
    matrix = [
        [0.0],
        [0.07738, 0.0],
        [0.06757, 0.11812, 0.0],
        [0.02383, 0.07952, 0.04707, 0.0]
    ]

    # Build the distance matrix and construct tree
    dm = DistanceMatrix(names, matrix)
    constructor = DistanceTreeConstructor()
    tree = constructor.nj(dm)

    # Plot tree
    Phylo.draw(tree, do_show=False)
    plt.gcf().set_size_inches(6, 4)
    plt.title("Eulemur phylogenetic tree")

    plt.show()
