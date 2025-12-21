# SwissVote

**A Secure, Transparent, and Privacy-Preserving Digital Voting System for Switzerland**

---

## Overview

SwissVote proposes a digital voting platform built on Swiss-controlled, democratically-legitimized infrastructure:

| Component | Purpose |
|-----------|---------|
| **[swiyu](https://www.eid.admin.ch/en)** | State-operated e-ID for voter authentication |
| **Cantonal Federation** | Decentralized validation across 26 cantons |
| **zk-SNARKs** | Zero-knowledge proofs for ballot secrecy |

**Core guarantee:** Voters can prove they voted without revealing how.

---

## Evolution

The original whitepaper proposed SwissID + ICP blockchain + zk-SNARKs:

📄 [Original Whitepaper (Google Docs)](https://docs.google.com/document/d/1MJ3bzYl7eHdMvZ2FyLJvJfyf9p_qzLGUVU4qqlB0RMo/edit)

Following Switzerland's approval of [swiyu](https://www.eid.admin.ch/en) (September 2025), we revised the architecture:

| Aspect | v1 (Original) | v2 (Current) |
|--------|---------------|--------------|
| Identity | SwissID (private) | swiyu (state-operated) |
| Infrastructure | ICP blockchain | Cantonal federation |
| Privacy | zk-SNARKs | zk-SNARKs |
| Sovereignty | Foreign platform | Fully Swiss |

📄 **[Current Whitepaper](./whitepaper.md)**

---

## Get Involved

We welcome contributions from cryptographers, security researchers, legal experts, and Swiss citizens.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

---

## License

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

