# DNA Sequence Analysis Toolkit
The DNA Sequence Analysis Toolkit is a miniproject which I've built in python.
DNA is made up of four bases: A, T, C, and G.
A pairs with T, and C pairs with G
Any mutation or misalignment in these bases can lead to mutations, now these mutations can be silent mutations or could cause unwanted physical and chemical changes in our body.

## This project does four things:
1. It calculates the percentage of GC and AT content
2. Gives us the reverse complement of an input sequence 
3. Gives us the codon frequency in a sequence 
4. Detects mutations between 2 sequences (input)
5. Translates codons into proteins
6. Gives us a visual chart of GC and AT content
7. Gives us a visual chart of specific codon frequency

## The concepts used in this project are:

1. Sets
2. Functions 
3. OOPs
4. String methods 
5. Dictionaries 
6. Exception handling 
7. Modules 
8. File I/O
9. Matplotlib library
10. seaborn library
11. User interface (Tkinter)

## Project Structure 

### 'utils.py'
In this file we have written the code which takes the input sequence (string) and gives us the validated sequence (string). Basically it corrects any faults the user has done while giving the input sequence

### 'dna.py'
In this file we have defined the functions of each of the attributes from 1-3 and 5. 

### 'mutation.py' 
For the mutation attribute we have created a separate file because this function take two input sequences unlike attributes 1-3 and 5 which only take one input sequence.



### 'visualise.py'
For visualisation, we have also created a separate file, as it is better to separate string output and visual output

### 'main.py' 
The code in this file is what gives the user the option to select their desirable attribute from 1-7. We have imported the functions from dna.py, mutation.py, and visualise.py in this file


## How to run: 
For making this application user friendly, I have used tkinter. The code and process behind that is stored in the file gui.py
**To run the program:**

**CLI Version:**
\`\`\`bash
python3 main.py
\`\`\`

**GUI Version:**
\`\`\`bash
python3 gui.py
\`\`\`

