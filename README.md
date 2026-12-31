# Notch Contract

[Study website](https://harsh23kashyap.github.io/notch-contract/)

An independent diagnostic of Equation8 in **mmFHE: mmWave Sensing with End-to-End Fully Homomorphic Encryption** (Ahmed, Gao, Armouti and Nandakumar; arXiv2603.22437v2). Full paper and appendices read; equation visually verified on PDF page6.

The printed zero interval `[floor(D/2),ceil(D/2))` is empty for even D. This repository tests that expression against an explicit one-DC-bin contract. It does not establish an author-code defect: the author project's Code link was disabled when checked. It does not reproduce the full sensing system.

## Results

All127 authored dimensions2–128, three masks: literal63/127passes, parity-safe127/127, identity0/127. Independent CKKS witness performs762 ciphertext/plaintext mask multiplications. First maximum absolute decryption error5.410417820428393e-7, below the frozen1e-4 tolerance. A fresh run passed and reproduced the semantic census exactly; randomized cryptographic errors differ normally. No clinical, gesture, security-strength or original GPU latency claim.

The application compiles public masks, compares support and authored spectrum power, allows wider-notch exploration and exports a review receipt. Browser calculations are plaintext and saved-witness replay, not live encryption.

## Run

Use Python3.12 or a platform with the pinned TenSEAL wheel:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python run_study.py fresh-results
.venv/bin/python check_study.py fresh-results
node check_browser_math.mjs
python3 -m http.server 4653 --directory site
```

`PROTOCOL.md` was committed privately at a54a5aa before runner8c6ff23 and first resultsb58234b. Public history is curated to exclude intake metadata and paper text; the scientific files retain their exact bytes. `SCIENTIFIC_SEAL.json` binds frozen inputs and first results. `verify_release.py` checks seals, independently checks saved results, executes a fresh encrypted witness and compares its deterministic census, checks browser projection and website hashes.

## Boundaries and attribution

Paper: https://arxiv.org/abs/2603.22437v2 ; author project: https://tahmed.com/projects/mmfhe/ . No author PDF/code, patient data, private keys or raw radar datasets bundled. TenSEAL is a separate implementation; no OpenFHE/FIDESlib or seven-kernel reproduction claim. Exact census is authored, not a prevalence estimate. Required third-party licenses remain with their packages; original code in this repository is MIT licensed.

Manual spoken screen-reader, OS reduced-motion,200%zoom, exhaustive contrast and external usability review remain uncompleted. Local keyboard, phone, theme, invalid-input, note persistence, export and real404/retry checks are recorded separately. No outreach is sent by this project.
