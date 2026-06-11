# Secure Blockchain-Based Electronic Voting System

A decentralized and tamper-resistant electronic voting system prototype built from scratch in Python. This project utilizes cryptographic hashing and object-oriented architecture to ensure data integrity, eliminate double-voting, and optimize transaction throughput.

##  Key Features

*   **Cryptographic Data Integrity:** Implements SHA-256 hashing to generate unique digital fingerprints for each block, ensuring sequential, immutable data links that render past vote manipulation impossible.
*   **Voter Registry Authentication Layer:** Integrates a secure verification layer using Python tracking sets to completely eliminate double-voting and unauthorized access.
*   **Parallel Multi-Chain Architecture:** Minimizes network latency and completely eliminates orphan block vulnerabilities by routing concurrent transactions to distinct, candidate-specific blockchains.
*   **System Resilience Validation:** Features an automated security auditing module capable of flagging system-wide data-alteration cyber attacks instantly.
*   **Data Persistence:** Automatically serializes and archives active election results to a structured `election_results.json` ledger file upon completion.

##  Tech Stack

*   **Language:** Python 3.x
*   **Libraries:** `hashlib`, `time`, `json`
*   **Concepts:** Cryptography, Object-Oriented Programming (OOP), Data Serialization, Network Latency Mitigation

##  How To Run

1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Run the main voting script using your terminal:
```bash
   python voting_system.py