from utils import validate_sequence
def detect_mutations(seq1, seq2):
    seq1 = validate_sequence(seq1)
    seq2 = validate_sequence(seq2)
    if len(seq1) != len(seq2):
        raise ValueError("Must be of same lenght")
    mutations = []
    for i, (base1, base2) in enumerate(zip(seq1, seq2)):
        if base1 != base2:
            mutations.append((i, base1, base2))
    return mutations