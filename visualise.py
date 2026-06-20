import matplotlib.pyplot as plt
def plot_gc_content(dna):
    gc = dna.gc_content()
    at = 100 - gc
    labels = ["GC Content", "AT Content"]
    values = [gc, at]
    plt.bar(labels, values, color=["blue", "green"])
    plt.title("GC v/s AT Content")
    plt.ylabel("Percentage%")
    plt.ylim(0,100)
    plt.show()
    
def plot_codon_frequency(dna):
    codon_freq = dna.codon_frequency()
    codons = list(codon_freq.keys())
    count = list(codon_freq.values())
    plt.bar(codons,count,color="green")
    plt.title("Codon Frequency")
    plt.xlabel("Codons")
    plt.ylabel("Frequency")
    plt.show()