# Democratic Infrastructure for the Digital Age
## A Secure, Transparent, and Privacy-Preserving Voting System for Switzerland

**Version 2.0**  
**December 2025**

---

## Abstract

Switzerland's democratic tradition is defined by direct participation. With over four federal votes annually and countless cantonal and municipal ballots, no nation asks more of its citizens. Yet the mechanics of participation remain rooted in paper and post — systems that, while trusted, face mounting challenges of accessibility, cost, and diaspora inclusion.

This paper proposes a digital voting system built entirely on Swiss-controlled, democratically-legitimized infrastructure. At its foundation is **swiyu**, the state-operated electronic identity approved by Swiss voters in September 2025. For integrity and decentralization, we propose a **Cantonal Federation Model** — leveraging Switzerland's existing political structure where mutual oversight between cantons provides natural resistance to manipulation. For ballot secrecy, **zero-knowledge cryptography** ensures that while every vote is verifiably counted, no one — not the system, not the government, not the voter themselves — can prove how any individual voted.

This is not a proposal to import foreign technology into Swiss democracy. It is a proposal to extend Swiss democratic infrastructure into the digital realm.

---

## Table of Contents

1. [The Case for Change](#1-the-case-for-change)
2. [Design Principles](#2-design-principles)
3. [System Architecture](#3-system-architecture)
4. [Swiyu Integration](#4-swiyu-integration)
5. [Cantonal Federation Model](#5-cantonal-federation-model)
6. [Zero-Knowledge Voting Protocol](#6-zero-knowledge-voting-protocol)
7. [Voter Experience](#7-voter-experience)
8. [Security Analysis](#8-security-analysis)
9. [Threat Model](#9-threat-model)
10. [Verifiability Framework](#10-verifiability-framework)
11. [Legal and Regulatory Alignment](#11-legal-and-regulatory-alignment)
12. [Implementation Roadmap](#12-implementation-roadmap)
13. [Open Questions and Future Work](#13-open-questions-and-future-work)
14. [Conclusion](#14-conclusion)
15. [References](#15-references)

---

## 1. The Case for Change

### 1.1 Current System Limitations

Switzerland's postal voting system, while functional, faces structural challenges:

**Accessibility Gaps**
- Approximately 800,000 Swiss citizens abroad face inconsistent postal delivery
- Voters with certain disabilities encounter barriers with paper ballots
- Young voters show declining participation rates

**Operational Costs**
- Printing, distribution, and manual counting consume significant resources
- Each federal vote costs an estimated CHF 30-50 million to administer
- Cantonal variations create administrative complexity

**Integrity Concerns**
- Postal interception is theoretically possible
- Manual counting introduces human error
- Limited auditability after ballots are separated from envelopes

### 1.2 Previous E-Voting Attempts

Switzerland's 2019 e-voting moratorium followed the discovery of critical vulnerabilities in the Swiss Post system. Key failures included:

- Insufficient source code transparency
- Reliance on proprietary foreign technology
- Cryptographic flaws in the verifiability mechanism
- Lack of public trust due to private-sector operation

This proposal directly addresses each of these failures.

### 1.3 What Has Changed

Two developments fundamentally alter the landscape:

**Swiyu (2025)**  
Swiss voters approved a state-operated digital identity system built on privacy-by-design principles. For the first time, Switzerland has democratically-legitimized digital authentication infrastructure.

**Cryptographic Maturity**  
Zero-knowledge proof systems have moved from academic research to production deployment. The mathematical foundations for verifiable-yet-private voting now exist.

The question is no longer "is secure e-voting possible?" but "will Switzerland build it?"

---

## 2. Design Principles

### 2.1 Core Requirements

Any acceptable system must satisfy:

| Requirement | Definition |
|-------------|------------|
| **Eligibility** | Only registered voters can cast ballots |
| **Uniqueness** | Each voter may vote at most once |
| **Secrecy** | No one can determine how any voter voted |
| **Integrity** | Votes cannot be altered after casting |
| **Verifiability** | Voters can confirm their vote was counted |
| **Coercion Resistance** | Voters cannot prove to others how they voted |

### 2.2 Additional Principles

**Swiss Sovereignty**  
All critical infrastructure must be operated by Swiss entities under Swiss law. No dependency on foreign platforms, corporations, or consensus mechanisms.

**Democratic Legitimacy**  
Every component should either already have democratic approval (swiyu) or align with existing constitutional structures (cantonal federation).

**Open Source**  
All source code must be publicly auditable. Security through obscurity is explicitly rejected.

**Graceful Degradation**  
System failures must never disenfranchise voters. Paper backup must always remain available.

**Minimal Trust**  
The system should remain secure even if any single actor — including the federal government — is compromised.

---

## 3. System Architecture

### 3.1 High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         VOTER                                   │
│                    (swiyu wallet)                               │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                   VOTING CLIENT                                 │
│           (open source, audited application)                    │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  1. Authenticate via swiyu (OID4VP)                     │   │
│  │  2. Generate encrypted ballot + zk-proof                │   │
│  │  3. Submit to cantonal nodes                            │   │
│  │  4. Receive inclusion receipt                           │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│              CANTONAL FEDERATION LAYER                          │
│                                                                 │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐  │
│  │ Zürich  │ │  Bern   │ │ Vaud    │ │ Geneva  │ │  ...    │  │
│  │  Node   │ │  Node   │ │  Node   │ │  Node   │ │ (26)    │  │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘  │
│       │          │          │          │          │           │
│       └──────────┴──────────┴──────────┴──────────┘           │
│                         │                                      │
│                         ▼                                      │
│              ┌─────────────────────┐                          │
│              │   Consensus Layer   │                          │
│              │ (threshold signing) │                          │
│              └─────────────────────┘                          │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                 PUBLIC BULLETIN BOARD                           │
│         (append-only, Merkle tree, mirrored)                    │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  • Encrypted ballots                                    │   │
│  │  • zk-proofs of validity                                │   │
│  │  • Inclusion proofs                                     │   │
│  │  • Final tally with correctness proof                   │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Component Summary

| Component | Function | Trust Assumption |
|-----------|----------|------------------|
| Swiyu Wallet | Voter authentication | Federal identity infrastructure |
| Voting Client | Ballot creation, encryption, proof generation | Open source, audited, runs locally |
| Cantonal Nodes | Vote reception, validation, storage | No single canton majority colludes |
| Consensus Layer | Threshold signatures, finality | Supermajority honesty |
| Bulletin Board | Public record, auditability | Append-only, multiply mirrored |

---

## 4. Swiyu Integration

### 4.1 Why Swiyu

Swiyu provides the missing foundation that previous e-voting attempts lacked:

| Property | Benefit for Voting |
|----------|-------------------|
| State-operated | No private-sector trust dependency |
| Democratically approved | Political legitimacy established |
| Privacy-by-design | Selective disclosure preserves anonymity |
| SSI architecture | Holder controls credential presentation |
| Open standards | OID4VP enables auditable integration |
| Legal framework | BGEID provides regulatory basis |

### 4.2 Authentication Flow

```
Voter                    Voting Client              Canton Verifier
  │                           │                           │
  │  1. Initiate vote         │                           │
  │ ─────────────────────────>│                           │
  │                           │                           │
  │  2. OID4VP Request        │                           │
  │ <─────────────────────────│                           │
  │                           │                           │
  │  3. Present swiyu         │                           │
  │     credential (selective │                           │
  │     disclosure)           │                           │
  │ ─────────────────────────>│                           │
  │                           │  4. Verify credential     │
  │                           │ ─────────────────────────>│
  │                           │                           │
  │                           │  5. Eligibility confirmed │
  │                           │ <─────────────────────────│
  │                           │                           │
  │  6. Ballot interface      │                           │
  │ <─────────────────────────│                           │
  │                           │                           │
```

### 4.3 Selective Disclosure

The voter presents only the minimum claims required:

**Disclosed:**
- Voting eligibility (boolean)
- Electoral district (canton/municipality)
- Unique voter identifier (one-way hash)

**NOT Disclosed:**
- Name
- Address
- Date of birth
- Any other personal data

This is achieved through SD-JWT selective disclosure — the swiyu credential contains all data, but the voter reveals only what's necessary.

### 4.4 Unlinkability

Critical: The credential presentation must not enable linking the authentication event to the later vote.

**Mechanism:**
1. Authentication produces a one-time pseudonymous identifier
2. This identifier is used to check eligibility and prevent double-voting
3. The identifier is then cryptographically blinded before ballot submission
4. The blinded identifier appears in the bulletin board
5. No party can link the swiyu authentication to the blinded ballot

---

## 5. Cantonal Federation Model

### 5.1 Rationale

Switzerland's federal structure already embeds mutual distrust between cantons into governance. This is a feature, not a bug. We leverage it.

**Political Reality:**
- No single canton dominates
- Cantons have constitutional autonomy
- Cross-cantonal collusion is politically implausible
- Existing infrastructure for inter-cantonal coordination exists

**Security Implication:**
- If vote integrity requires k-of-26 cantonal nodes to be honest
- And cantons have adversarial incentives toward each other
- Then corruption requires implausible coordination

### 5.2 Node Architecture

Each canton operates a validation node:

```
┌─────────────────────────────────────────────────┐
│              CANTONAL NODE                      │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │  Vote Reception Service                 │   │
│  │  - Accepts encrypted ballots            │   │
│  │  - Validates zk-proofs                  │   │
│  │  - Checks voter eligibility             │   │
│  │  - Prevents double voting               │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │  Bulletin Board Mirror                  │   │
│  │  - Full copy of all votes               │   │
│  │  - Merkle tree verification             │   │
│  │  - Independent integrity checks         │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │  Threshold Signature Shard              │   │
│  │  - Participates in distributed signing  │   │
│  │  - No single canton holds full key      │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │  Tally Participation                    │   │
│  │  - Contributes to threshold decryption  │   │
│  │  - Verifies final count                 │   │
│  └─────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

### 5.3 Consensus Mechanism

**Vote Acceptance:**
A ballot is accepted when a threshold of cantonal nodes (e.g., 18 of 26) confirm:
- Valid zk-proof
- Eligible voter
- No prior vote from this identifier

**Finality:**
The bulletin board entry becomes final when threshold-signed by cantonal nodes.

**Tally:**
Decryption requires threshold participation — no single canton can decrypt individual votes.

### 5.4 Failure Handling

| Scenario | Response |
|----------|----------|
| Single node offline | System continues with remaining nodes |
| Multiple nodes offline | Graceful degradation, extended voting period if needed |
| Node produces invalid data | Automatically excluded by other nodes |
| Catastrophic failure | Paper ballot fallback activated |

---

## 6. Zero-Knowledge Voting Protocol

### 6.1 The Core Problem

We need to prove:
1. The voter is eligible
2. The ballot is well-formed (exactly one valid choice)
3. The vote was counted in the tally

Without revealing:
1. Which choice the voter made
2. Any link between voter identity and ballot

### 6.2 Cryptographic Building Blocks

| Primitive | Purpose |
|-----------|---------|
| ElGamal Encryption | Homomorphic ballot encryption |
| zk-SNARKs | Prove ballot validity without revealing content |
| Threshold Decryption | No single party can decrypt |
| Merkle Trees | Efficient inclusion proofs |
| Commitment Schemes | Bind votes before revealing |

### 6.3 Protocol Outline

**Setup Phase (Before Election):**
1. Cantonal nodes perform distributed key generation
2. Each canton holds a share of the decryption key
3. Public encryption key is published
4. Election parameters (candidates, districts) are committed

**Voting Phase:**
```
Voter:
1. Authenticate via swiyu → receive blinded credential
2. Select candidate in voting client
3. Client encrypts vote: E(vote) under election public key
4. Client generates zk-SNARK proof π:
   - "This ciphertext contains exactly one valid vote"
   - "I know the plaintext corresponding to this ciphertext"
   - Without revealing which candidate
5. Submit (E(vote), π, blinded_credential) to cantonal nodes

Cantonal Nodes:
6. Verify π is valid
7. Verify blinded_credential is eligible and unused
8. Mark credential as used (prevent double voting)
9. Add E(vote) to bulletin board with threshold signature
10. Return inclusion receipt to voter
```

**Tally Phase:**
```
1. Voting period ends
2. Threshold of cantons participate in decryption
3. Homomorphic tally: E(v1) × E(v2) × ... = E(sum)
4. Threshold decryption reveals only the sum
5. zk-proof published: "This tally correctly decrypts these ballots"
6. Results published with cryptographic proof of correctness
```

### 6.4 Proof System Selection

We recommend **Groth16** or **PLONK** for zk-SNARKs:

| System | Pros | Cons |
|--------|------|------|
| Groth16 | Small proofs, fast verification | Requires trusted setup per circuit |
| PLONK | Universal trusted setup, flexible | Larger proofs |

**Trusted Setup Consideration:**
A multi-party computation ceremony involving all cantons can generate the trusted setup. As long as one participant is honest, the setup is secure. This aligns with our cantonal trust model.

### 6.5 The Receipt Problem Solved

The voter receives:

```
┌─────────────────────────────────────────────────┐
│                 VOTE RECEIPT                    │
├─────────────────────────────────────────────────┤
│  Ballot Commitment:    0x7a3f...8b2c            │
│  Inclusion Proof:      [Merkle path]            │
│  Block Number:         147,832                  │
│  Timestamp:            2026-03-15T14:32:07Z     │
│  Cantonal Signatures:  [threshold sig]          │
├─────────────────────────────────────────────────┤
│  ✓ This vote is included in the final tally    │
│  ✗ This receipt does NOT reveal your choice    │
└─────────────────────────────────────────────────┘
```

**What the voter can prove:** "I voted, and my vote was counted"

**What the voter cannot prove:** "I voted for candidate X"

This is essential for coercion resistance. A voter cannot sell their vote because they cannot prove how they voted.

---

## 7. Voter Experience

### 7.1 Prerequisites

- Smartphone with swiyu wallet installed
- Verified e-ID credential in wallet
- Voting client app (or web application)

### 7.2 Voting Flow

```
Step 1: Open voting client
        ┌─────────────────────────┐
        │   🗳️ Swiss eVote       │
        │                         │
        │   Federal Vote          │
        │   March 15, 2026        │
        │                         │
        │   [Authenticate with    │
        │        swiyu]           │
        └─────────────────────────┘

Step 2: Authenticate
        ┌─────────────────────────┐
        │   swiyu requests:       │
        │                         │
        │   Share your voting     │
        │   eligibility?          │
        │                         │
        │   ○ Electoral district  │
        │   ○ Eligibility status  │
        │                         │
        │   [Approve]  [Decline]  │
        └─────────────────────────┘

Step 3: Cast ballot
        ┌─────────────────────────┐
        │   Initiative XYZ        │
        │                         │
        │   ○ Yes                 │
        │   ○ No                  │
        │                         │
        │   [Submit Vote]         │
        └─────────────────────────┘

Step 4: Confirmation
        ┌─────────────────────────┐
        │   ✓ Vote Recorded       │
        │                         │
        │   Your vote has been    │
        │   encrypted and         │
        │   submitted.            │
        │                         │
        │   Receipt: 7a3f...8b2c  │
        │                         │
        │   [Verify] [Done]       │
        └─────────────────────────┘

Step 5: Post-election verification (optional)
        ┌─────────────────────────┐
        │   ✓ Vote Verified       │
        │                         │
        │   Your vote was         │
        │   included in the       │
        │   final tally.          │
        │                         │
        │   Merkle proof: valid   │
        │   Tally proof: valid    │
        └─────────────────────────┘
```

### 7.3 Accessibility

| Need | Accommodation |
|------|---------------|
| Visual impairment | Screen reader compatibility, audio ballot |
| Motor impairment | Switch access, voice control |
| Cognitive accessibility | Simple language option, guided mode |
| No smartphone | Supervised voting stations with shared devices |
| No digital ID | Paper ballot always available |

---

## 8. Security Analysis

### 8.1 Security Properties

| Property | Mechanism | Confidence |
|----------|-----------|------------|
| **Ballot Secrecy** | ElGamal encryption + threshold decryption | Information-theoretic |
| **Integrity** | zk-SNARK validity proofs | Computational (cryptographic) |
| **Eligibility** | swiyu credential verification | Institutional (federal ID) |
| **Uniqueness** | Nullifier/double-vote prevention | Computational |
| **Verifiability** | Merkle inclusion proofs | Computational |
| **Coercion Resistance** | Receipt does not reveal vote | Information-theoretic |

### 8.2 Attack Resistance

| Attack | Mitigation |
|--------|------------|
| Vote manipulation | zk-proofs make invalid votes detectable |
| Ballot stuffing | Eligibility check via swiyu, nullifiers prevent duplicates |
| Vote buying | Receipt doesn't prove vote content |
| Voter coercion | Same as vote buying |
| Server compromise | Threshold architecture, no single point of failure |
| Client malware | Verifiable computation, voter can verify receipt |
| Network attacks | TLS, signed responses, multiple submission paths |
| Denial of service | Distributed infrastructure, paper fallback |

### 8.3 What We Cannot Prevent

**Device Compromise:**
If a voter's device is fully compromised, the malware could potentially alter the vote before encryption. Mitigation: voter verification via independent device, return codes.

**Metadata Leakage:**
Timing of vote submission reveals that a person voted. Mitigation: anonymous submission channels (Tor), submission windows.

**Sophisticated State Actors:**
A nation-state adversary with capabilities across multiple cantons and federal infrastructure poses challenges. Mitigation: this is also true for paper voting; threshold cryptography raises the bar significantly.

---

## 9. Threat Model

### 9.1 Adversary Capabilities

We consider adversaries who can:

| Capability | Assumed? |
|------------|----------|
| Compromise individual voter devices | Yes |
| Compromise individual cantonal nodes | Yes |
| Compromise minority of cantons (<18) | Yes |
| Compromise federal infrastructure | Yes |
| Compromise majority of cantons (≥18) | No |
| Break cryptographic primitives | No |
| Compromise swiyu at federal level | Partial |

### 9.2 Trust Assumptions

**Must Trust:**
- Cryptographic hardness (discrete log, etc.)
- Threshold honesty among cantons (>50%)
- Voter's device during vote casting (or verification afterward)

**Need NOT Trust:**
- Any single canton
- Federal IT infrastructure
- Network integrity
- Bulletin board operators

### 9.3 Failure Modes

| Failure | Impact | Recovery |
|---------|--------|----------|
| Crypto break | Catastrophic | None (affects all digital systems) |
| Supermajority collusion | Vote integrity lost | Paper recount, political crisis |
| swiyu compromise | Eligibility fraud | Detect via voter roll audits |
| Client compromise | Individual vote altered | Voter verification catches |

---

## 10. Verifiability Framework

### 10.1 Levels of Verifiability

**Individual Verifiability:**
Each voter can verify their own vote was correctly recorded.
- Receipt contains commitment to encrypted vote
- Voter can recompute commitment from their choice
- Merkle proof shows inclusion in bulletin board

**Universal Verifiability:**
Anyone can verify the tally is correct.
- All encrypted ballots are public
- All zk-proofs are public
- Tally proof demonstrates correct computation
- No special access required

**Eligibility Verifiability:**
The voter roll can be audited.
- Number of votes ≤ number of eligible voters
- Statistical sampling can verify eligibility

### 10.2 Audit Procedures

**Pre-Election:**
- Public review of source code
- Third-party security audits
- Trusted setup ceremony with cantonal participation
- Test elections with known outcomes

**During Election:**
- Real-time bulletin board monitoring
- Cantonal cross-verification
- Anomaly detection systems

**Post-Election:**
- Public tally verification
- Statistical audits
- Comparison with paper ballot samples (parallel testing)

---

## 11. Legal and Regulatory Alignment

### 11.1 Constitutional Basis

Article 34 of the Swiss Federal Constitution guarantees political rights. Any e-voting system must ensure these rights are not diminished.

### 11.2 Relevant Legislation

| Law | Relevance |
|-----|-----------|
| Federal Act on Political Rights (BPR) | Core voting requirements |
| BGEID (e-ID Act) | Swiyu legal framework |
| Data Protection Act (DSG) | Privacy requirements |
| Ordinance on Electronic Voting (VEleS) | Technical requirements |

### 11.3 VEleS Compliance

The Federal Chancellery's requirements for e-voting systems include:

| Requirement | This Proposal |
|-------------|---------------|
| Individual verifiability | ✓ Receipt + Merkle proof |
| Universal verifiability | ✓ Public bulletin board + tally proof |
| Source code publication | ✓ Fully open source |
| Independent audits | ✓ Built into process |
| Paper trail | ✓ Optional paper backup |

### 11.4 Path to Authorization

1. Federal Chancellery technical review
2. Independent security audit
3. Cantonal pilot approval
4. Limited deployment (Swiss abroad first)
5. Gradual expansion with continuous evaluation

---

## 12. Implementation Roadmap

### Phase 1: Foundation (Year 1)

**Objectives:**
- Establish legal and governance framework
- Complete cryptographic protocol specification
- Begin open source development

**Milestones:**
- [ ] Formal security proof of protocol
- [ ] Reference implementation (prototype)
- [ ] Cantonal working group established
- [ ] Federal Chancellery preliminary review

**Deliverables:**
- Protocol specification document
- Prototype source code
- Governance charter

### Phase 2: Development (Year 2)

**Objectives:**
- Production implementation
- Security audits
- Cantonal node deployment (testnet)

**Milestones:**
- [ ] Voting client (iOS, Android, Web)
- [ ] Cantonal node software
- [ ] Swiyu integration complete
- [ ] First independent security audit
- [ ] Testnet with all 26 cantons

**Deliverables:**
- Production-ready code
- Audit reports
- Operational documentation

### Phase 3: Pilot (Year 3)

**Objectives:**
- Limited real-world deployment
- Swiss abroad participation
- Continuous security assessment

**Milestones:**
- [ ] Federal Chancellery authorization for pilot
- [ ] Pilot with 3-5 cantons
- [ ] Swiss abroad voting in one federal election
- [ ] Public bug bounty program
- [ ] Second independent audit

**Deliverables:**
- Pilot evaluation report
- Refined system based on feedback
- Public trust assessment

### Phase 4: Expansion (Years 4-5)

**Objectives:**
- Gradual nationwide rollout
- Continuous improvement
- International knowledge sharing

**Milestones:**
- [ ] All cantons operational
- [ ] Available for all federal votes
- [ ] Cantonal and municipal integration
- [ ] Long-term sustainability model

---

## 13. Open Questions and Future Work

### 13.1 Technical

**Post-Quantum Cryptography:**
Current zk-SNARKs rely on elliptic curve assumptions vulnerable to quantum computers. Migration path to post-quantum schemes needed.

**Proximity Voting:**
OID4VP over BLE could enable in-person verification at polling stations. Requires further evaluation.

**Offline Voting:**
Can cryptographic voting work with intermittent connectivity? Deferred submission with later proof generation is theoretically possible.

### 13.2 Governance

**Cantonal Coordination:**
Formal agreements needed between cantons for node operation, key ceremonies, and dispute resolution.

**International Standards:**
Alignment with EU eIDAS 2.0 and potential cross-border voting for EU/Swiss citizens.

### 13.3 Social

**Public Trust:**
Technical security is necessary but not sufficient. Public education and transparent process are essential.

**Digital Divide:**
E-voting must complement, not replace, paper voting until accessibility is universal.

---

## 14. Conclusion

### 14.1 The Argument

Switzerland built swiyu because digital identity infrastructure matters. Citizens approved it because they trust the design principles: privacy by design, state operation, user control, open source.

Those same principles apply to voting — with even greater force. If swiyu is trusted for identity verification, tax filing, and financial services, the argument that it's inadequate for marking a ballot is incoherent.

This proposal does not ask Switzerland to trust foreign blockchain platforms or private corporations. It asks Switzerland to trust:

1. **Swiyu** — which Swiss voters already approved
2. **Cantonal federation** — which Swiss governance already embodies
3. **Mathematics** — which doesn't care about politics

### 14.2 The Choice

Switzerland can continue with postal voting — a system that works but struggles with accessibility, diaspora inclusion, and cost.

Or Switzerland can extend its democratic infrastructure into the digital age, using tools it already built and principles it already endorses.

The technology is ready. The infrastructure exists. The only remaining question is political will.

### 14.3 Call to Action

We invite:

- **Federal Chancellery** to evaluate this proposal against VEleS requirements
- **Cantonal governments** to participate in the working group
- **Security researchers** to review and challenge the protocol
- **Civil society** to engage in public discourse
- **Swiss citizens abroad** to advocate for digital participation

Democracy is not a static institution. It evolves with society. The question is whether Switzerland will lead that evolution or follow it.

---

## 15. References

### Standards and Specifications

1. W3C Decentralized Identifiers (DID) v1.0
2. DID:webvh Specification v0.3
3. SD-JWT and SD-JWT VC (IETF drafts)
4. OpenID for Verifiable Credential Issuance (OID4VCI)
5. OpenID for Verifiable Presentations (OID4VP)
6. Token Status List (IETF draft)

### Swiss Legal Framework

7. Federal Constitution, Article 34 (Political Rights)
8. Federal Act on Political Rights (BPR)
9. Federal Act on Electronic Identity (BGEID)
10. Ordinance on Electronic Voting (VEleS)
11. Data Protection Act (DSG)

### Cryptographic Foundations

12. Groth, J. (2016). "On the Size of Pairing-based Non-interactive Arguments"
13. Gabizon, A., Williamson, Z., Ciobotaru, O. (2019). "PLONK: Permutations over Lagrange-bases for Oecumenical Noninteractive arguments of Knowledge"
14. ElGamal, T. (1985). "A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms"

### E-Voting Research

15. Adida, B. (2008). "Helios: Web-based Open-Audit Voting"
16. Cortier, V., et al. (2019). "Belenios: A Simple Private and Verifiable Electronic Voting System"
17. Microsoft ElectionGuard Documentation
18. Swiss Post E-Voting Source Code Review (2019)

### Swiyu Documentation

19. swiyu Technical Documentation (https://swiyu-admin-ch.github.io/)
20. Swiss Trust Protocol Specification
21. swiyu Interoperability Profile

---

## Appendix A: Glossary

| Term | Definition |
|------|------------|
| **Bulletin Board** | Public, append-only ledger of encrypted votes |
| **Cantonal Node** | Infrastructure operated by each canton |
| **ElGamal** | Encryption scheme with homomorphic properties |
| **OID4VP** | OpenID for Verifiable Presentations |
| **SD-JWT** | Selective Disclosure JSON Web Token |
| **SSI** | Self-Sovereign Identity |
| **swiyu** | Swiss federal e-ID wallet and trust infrastructure |
| **Threshold Cryptography** | Schemes requiring cooperation of multiple parties |
| **zk-SNARK** | Zero-Knowledge Succinct Non-Interactive Argument of Knowledge |

---

## Appendix B: Comparison with Previous Proposals

| Aspect | Swiss Post (2019) | Original Whitepaper | This Proposal |
|--------|-------------------|---------------------|---------------|
| Identity | Proprietary | SwissID (private) | swiyu (state) |
| Infrastructure | Centralized | ICP blockchain | Cantonal federation |
| Privacy Tech | Flawed | zk-SNARKs | zk-SNARKs |
| Source Code | Partial release | Not specified | Fully open source |
| Democratic Legitimacy | None | None | swiyu approved by voters |
| Swiss Sovereignty | Spanish vendor | Foreign blockchain | Fully Swiss |
| Trust Model | Single operator | Blockchain consensus | Cantonal threshold |

---

## Appendix C: Cryptographic Protocol Specification

*[Detailed formal specification to be developed in Phase 1]*

---

**Document Version:** 2.0  
**Last Updated:** December 2025  
**Status:** Proposal for Public Comment  
**License:** CC BY-SA 4.0

---

*"The ballot is stronger than the bullet."* — Abraham Lincoln

*"But only if you can trust it."* — Swiss addendum
