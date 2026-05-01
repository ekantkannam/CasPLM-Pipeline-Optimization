"""
Smart Domain Cropping & API Orchestration for Cas-Protein Validation
Author: Ekant Kumar Kannam
Target: Mandrake Bioworks
"""

import requests
import urllib3

# Suppress SSL warnings for clean output
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def validate_domain(fasta_path, output_pdb_path):
    # 1. Read the top candidate
    with open(fasta_path, 'r') as f:
        name = f.readline().strip()[1:]
        seq = "".join(line.strip() for line in f if not line.startswith(">"))
    
    short_name = name.split('|')[0]
    
    # 2. Domain Cropping (First 400aa) to bypass API limits
    cropped_seq = seq[:400]
    print(f"✂️ Cropping {short_name} to {len(cropped_seq)}aa for API compliance.")
    
    # 3. API Orchestration
    print("🌐 Sending to ESMFold API...")
    url = "https://api.esmatlas.com/foldSequence/v1/pdb/"
    response = requests.post(url, data=cropped_seq, verify=False)
    
    if response.status_code == 200:
        with open(output_pdb_path, "w") as f:
            f.write(response.text)
            
        # Extract pLDDT confidence score from B-factor column
        scores = [float(line[60:66].strip()) for line in response.text.split('\n') if line.startswith("ATOM") and " CA " in line]
        plddt = sum(scores) / len(scores) if scores else 0.0
        
        print(f"✅ Success! Structure saved to {output_pdb_path}")
        print(f"📊 Domain pLDDT Score: {plddt:.2f}")
    else:
        print(f"❌ API Error {response.status_code}: {response.text}")

if __name__ == "__main__":
    fasta_file = "../data/top_candidates.fa"
    output_file = "../results/Candidate_Structural_1_cropped.pdb"
    validate_domain(fasta_file, output_file)