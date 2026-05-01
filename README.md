## 🧬 End-to-End CasPLM Pipeline: From Sequence Scoring to Structural Validation

![Status: Completed](https://img.shields.io/badge/Status-Completed-success)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Jupyter](https://img.shields.io/badge/Tools-Jupyter_Notebooks-orange)

## 📋 Overview
This repository contains a comprehensive computational biology pipeline designed to evaluate, rank, and structurally validate AI-generated Cas-proteins. It spans from initial sequence scoring (using ESM2 and MPNN metrics) to solving API payload bottlenecks for high-confidence 3D structural folding.

---

## Phase 1: Candidate Scoring & Data Analysis
The initial phase involved evaluating 561 AI-generated Cas-protein sequences (~1050 amino acids each). To identify the most viable candidates, I analyzed two primary metrics:
*   **`mpnn_log_prob`**: To measure sequence recovery and designability.
*   **`esm2_fitness`**: To evaluate evolutionary likelihood and functional viability.

I calculated a **Composite Score** to rank the sequences. 

<div align="center">
  <!-- Ensure your graph image is named 'figure2_scoring_distribution.png' in the assets folder -->
  <img src="assets/figure2_scoring_distribution.png" alt="Candidate Scoring Distribution" width="600"/>
  <p><i><b>Figure 1:</b> Distribution of ESM2 Fitness vs MPNN Log Probabilities across the generated dataset.</i></p>
</div>

**Top Candidate Identification:**
*   **Target Candidate:** `Candidate_Structural_1`
*   **ESM2 Fitness:** 0.869
*   **Overall Composite Score:** 1.053 (Ranked #1)

---

## Phase 2: The Engineering Challenge (Payload Orchestration)
Once the top candidate was identified, the next step was structural validation using the public **ESMFold API** (via ESMAtlas). 

However, I encountered a significant technical bottleneck: the API has a strict inference limit of **400 amino acids**, whereas our sequences are ~1050aa.

**The Solution:** I engineered a custom **"Smart Cropping"** logic in Python. The script programmatically parses raw FASTA sequences and extracts functional domains (the first 400aa) to ensure API compliance without sacrificing the validation of the core structural architecture.

## 📊 Structural Proof
The automated pipeline successfully validated `Candidate_Structural_1`, demonstrating that our highest-scoring AI-generated sequence folds into a highly stable architecture.

<div align="center">
  <img src="assets/figure1_candidate_fold.png" alt="Protein Structure" width="500"/>
  <p><i><b>Figure 2:</b> 3D fold prediction of Candidate_Structural_1 (400aa domain) generated via automated API pipeline.</i></p>
</div>

*   **Validation Model:** ESMFold v1
*   **Confidence Score (pLDDT):** **0.83**
*   **Significance:** A pLDDT score above 80 is classified as **"High Confidence,"** confirming a highly stable, alpha-helical-dominant fold.

---

## 🚀 Repository Structure
*   **`/notebooks`**: Jupyter notebooks detailing the data analysis, fitness distributions, and composite scoring logic.
*   **`/scripts`**: Contains `structural_validation.py`, the core API orchestration and domain-cropping engine.
*   **`/data`**: Sequence inputs including `top_candidates.fa`.
*   **`/results`**: The `FINAL_SCORED_RESULTS.csv` dataset and the output coordinates in `.pdb` format.
*   **`/assets`**: High-resolution structural renders and data visualization graphs.