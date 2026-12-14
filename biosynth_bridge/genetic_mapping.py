# Map DNA sequences to digital structures

def map_dna_to_digital(dna_sequence):
    """
    Maps a DNA sequence to a digital representation.
    For simplicity, this example maps DNA to binary (A -> 00, T -> 01, C -> 10, G -> 11).

    Args:
    - dna_sequence (str): A string representing the DNA sequence (e.g., "ATCG").

    Returns:
    - digital_representation (str): A binary string representing the digital form of the DNA.
    """
    if not isinstance(dna_sequence, str):
        raise TypeError("dna_sequence must be a string")

    mapping = {'A': '00', 'T': '01', 'C': '10', 'G': '11'}
    normalized_sequence = dna_sequence.upper()
    invalid_nucleotides = set(normalized_sequence) - set(mapping)
    if invalid_nucleotides:
        invalid = ", ".join(sorted(invalid_nucleotides))
        raise ValueError(f"Invalid DNA nucleotide(s): {invalid}")

    return ''.join(mapping[nucleotide] for nucleotide in normalized_sequence)

if __name__ == "__main__":
    # Example mapping
    dna_sequence = "ATCG"
    digital_rep = map_dna_to_digital(dna_sequence)
    print(f"Digital Representation: {digital_rep}")
