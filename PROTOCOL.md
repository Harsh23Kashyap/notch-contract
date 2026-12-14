# Notch Contract: prospective equation-level diagnostic

Frozen before executing new mask or ciphertext outcomes, 14 December 2026.

Source: Ahmed, Gao, Armouti and Nandakumar, mmFHE, arXiv2603.22437v2, full17-page paper read including appendices. Equation8 visually checked on PDF page6: zero for integer d in [floor(D/2),ceil(D/2)), one otherwise. The author project page's Code link is disabled; repository search returned no mmFHE repository. This diagnoses the printed formula, not an established implementation defect.

Question: does the literal expression satisfy a one-DC-bin suppression contract for odd and even fftshift dimensions, and can a ciphertext implementation preserve arithmetic faithfully while failing that contract?

Finite authored census: every dimension D=2..128 inclusive (127). DC index is floor(D/2), corresponding to a conventional fftshift ordering. Compare literal Eq8, a parity-safe mask zeroing exactly that DC bin, and identity control. No width selection or source data. Every spectrum has real[d]=(d+1)/D except DC=4, imaginary[d]=(-1)^d*(d+1)/(2D) except DC=-2. This is synthetic frequency-domain input, not acquired radar or a reconstruction of source participants. Evaluate exact mask support, whether DC is zeroed, all non-DC bins preserved, DC power and total retained non-DC power. Exact finite results need no population confidence interval.

Encrypted witness: TenSEAL0.3.18 CKKS, polynomial modulus8192, coefficient modulus[60,40,40,60], global scale2^40; no bootstrapping, no rotations. Encrypt real and imaginary components separately once per dimension, evaluate all three plaintext masks, decrypt and compare against each mask's exact plaintext output. This is762 ciphertext-mask multiplications and762 encrypted vector components checked; not the authors' OpenFHE/FIDESlib stack or seven-kernel system. One fresh random key context per execution; never serialize secret keys. Fixed maximum absolute error tolerance1e-4 across all bins. Record first failure and stop if arithmetic fails; no parameter tuning to obtain a pass. Realized errors/timings are machine-specific; no128-bit-security or original latency claim.

Primary semantic endpoint: number of dimensions where literal Eq8 fails one-DC-bin contract versus parity-safe mask. Identity is a negative control. Secondary: ciphertext agreement can hold independently of the semantic endpoint. Full127 dimensions reported, not a favorable subset. Fresh crypto run checks tolerances and deterministic semantic projection, not bit-identical ciphertext or stochastic decryption errors.

Independent checker: integer mask enumeration and Fraction arithmetic using a separately written output oracle; validate all masks/counts/powers. Cryptographic execution is a single library implementation, not independently cryptographically audited. Application should compile a public mask from D and explicit center radius, validate inputs, show original versus parity-safe contract, and export a receipt. Custom inputs are an authored calculator, outside the frozen study. Wider notches cannot claim to preserve all neighboring signal. Application never handles patient data or secret keys.

No claim of gesture/clinical accuracy improvement, no author-code defect claim, no full paper reproduction. Preserve negative results, source attribution, all first outputs and checks. No outreach.
