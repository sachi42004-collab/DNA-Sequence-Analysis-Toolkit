from utils import validate_sequence
codon_table = {
    'TTT': 'Phe', 'TTC': 'Phe', 'TTA': 'Leu', 'TTG': 'Leu',
    'CTT': 'Leu', 'CTC': 'Leu', 'CTA': 'Leu', 'CTG': 'Leu',
    'ATT': 'Ile', 'ATC': 'Ile', 'ATA': 'Ile', 'ATG': 'Met',
    'GTT': 'Val', 'GTC': 'Val', 'GTA': 'Val', 'GTG': 'Val',
    'TCT': 'Ser', 'TCC': 'Ser', 'TCA': 'Ser', 'TCG': 'Ser',
    'CCT': 'Pro', 'CCC': 'Pro', 'CCA': 'Pro', 'CCG': 'Pro',
    'ACT': 'Thr', 'ACC': 'Thr', 'ACA': 'Thr', 'ACG': 'Thr',
    'GCT': 'Ala', 'GCC': 'Ala', 'GCA': 'Ala', 'GCG': 'Ala',
    'TAT': 'Tyr', 'TAC': 'Tyr', 'TAA': 'Stop','TAG': 'Stop',
    'CAT': 'His', 'CAC': 'His', 'CAA': 'Gln', 'CAG': 'Gln',
    'AAT': 'Asn', 'AAC': 'Asn', 'AAA': 'Lys', 'AAG': 'Lys',
    'GAT': 'Asp', 'GAC': 'Asp', 'GAA': 'Glu', 'GAG': 'Glu',
    'TGT': 'Cys', 'TGC': 'Cys', 'TGA': 'Stop','TGG': 'Trp',
    'CGT': 'Arg', 'CGC': 'Arg', 'CGA': 'Arg', 'CGG': 'Arg',
    'AGT': 'Ser', 'AGC': 'Ser', 'AGA': 'Arg', 'AGG': 'Arg',
    'GGT': 'Gly', 'GGC': 'Gly', 'GGA': 'Gly', 'GGG': 'Gly'
}
class DNASequence:
    def __init__(self,seq):
        self.sequence = validate_sequence(seq)
        if len(self.sequence) < 3:          #validating lenght of sequence
            raise ValueError("Sequence too Short")
#calculating GC content
    def gc_content(self):
        G = self.sequence.count("G")
        C = self.sequence.count("C")
        R = G + C
        gc = R/len(self.sequence) * 100
        return round(gc,2)
#reverse complement
    def reverse_complement(self):
        complement = {
        "A" : "T",
        "G" : "C",
        "T" : "A",
        "C" : "G"
        }
        comp = ""
        for base in self.sequence:
            comp = comp + complement[base]
        return comp[::-1]
#codon frequency
    def codon_frequency(self):
        codon_freq = {}
        for i in range(0, len(self.sequence),3):
            codon = self.sequence[i:i+3]
            if codon in codon_freq:
                codon_freq[codon] += 1
            else:
                codon_freq[codon] = 1

        return codon_freq
 #translating codon to proteins (amino acid)       
    def translate(self):
        start = self.sequence.find("ATG")
        if start == -1:
            return []
        protein = []
        for i in range(start,len(self.sequence),3):
           codon = self.sequence[i:i+3] 
           if len(codon) < 3:
                break 
           amino_acid = codon_table[codon]
           if amino_acid == "Stop":
                break
           else:
                protein.append(amino_acid)
        return protein 
