#validate_sequence: it takes the input (string) and returns the value (string) that is it has 2 parameters


def validate_sequence(seq):
    seq = seq.strip()
    seq = seq.upper()
    if len(seq) == 0:
        raise ValueError("Sequence cannot be empty")
    # set("ATCG")
    # set(seq)
    invalid = set(seq) - set("ATCG")        #finds characters in the seq that are not valid DNA bases
    if invalid:
        raise ValueError("Invalid Characters Found")
    return seq 