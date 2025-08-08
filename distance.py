from Bio import AlignIO
from Bio.Phylo.TreeConstruction import DistanceCalculator

def calculate_distance_matrix(alignment_file):
    # Load the alignment
    alignment = AlignIO.read(alignment_file, "fasta")
    
    # Create distance calculator
    calculator = DistanceCalculator("identity")

    # Compute pairwise distances
    distance_matrix = calculator.get_distance(alignment)
    
    return distance_matrix

if __name__ == "__main__":
    # Alignment files going into the matrix
    aligned_files = [
        "aligned_NC_012769_021948",
        "aligned_NC_012769_CM083855",
        "aligned_NC_021771_021948",
        "aligned_NC_012769_012881",
        "aligned_NC_021771_CM083855",
        "aligned_NC_021948_CM083855",
    ]
    
    # Calculate matrix
    for filename in aligned_files:
            distance_matrix = calculate_distance_matrix(filename)
            print(f"\nDistance matrix for {filename}:")
            print(distance_matrix)


            
