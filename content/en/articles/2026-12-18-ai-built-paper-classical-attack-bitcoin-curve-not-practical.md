---
title: An AI-built paper claims a classical attack on bitcoin's curve. Its own math says not yet
date: 2026-12-18T21:29:00+09:00
category: Technology
author: Scott Park
region: US
summary: A Tsinghua postdoc has posted a 37-page preprint, written largely with OpenAI's Codex, that claims a faster way to solve the math behind bitcoin and ether signatures on ordinary computers. By the paper's own estimate, it is still about 8 million times slower than the best existing attack on a 256-bit key. The urgency comes from elsewhere: roughly a third of all ether already sits behind public keys anyone can read.
image: media/articles/2026-12-18-ai-built-paper-classical-attack-bitcoin-curve-not-practical.png
image_alt: Chart comparing operations needed to break a 256-bit elliptic-curve key: Pollard's rho at 2^128 versus the new preprint's own estimate of 2^151, about 8 million times slower. About 34.4% of ETH supply, roughly 42 million ETH, sits behind public keys already visible on-chain
image_note: AI-made graphic (summary of this article)
---
Two numbers sit at the center of this week's scare: 2 to the power of 151, and 2 to the power of 128.

The first is how many operations a new preprint estimates its algorithm would need to recover a private key on a 256-bit elliptic curve, the size bitcoin and Ethereum use. The second is the cost of Pollard's rho, the decades-old method that is already the best known classical attack and is itself far beyond any computer on Earth. The gap between them is about 8 million times. In other words, the new method is a long way behind the old one at the key size that matters for crypto wallets.

That has not stopped the paper from becoming the most argued-over document in crypto security this week. It is titled "Elliptic Curve Discrete Logarithms in L[1/2] Time," runs 37 pages, and was posted by Kaiyi Zhang, a postdoctoral researcher at Tsinghua University. It claims a deterministic algorithm, run on ordinary hardware rather than a quantum computer, that solves the elliptic-curve discrete logarithm problem in what mathematicians call subexponential time, for any elliptic curve over a finite field. That family includes secp256k1, the curve behind bitcoin and Ethereum signatures.

## 2^151 versus 2^128

The discrete logarithm problem is the lock on a crypto wallet. Your public key is computed from your private key with a one-way operation on the curve. Going forward is easy. Going backward, from the public key to the private one, is supposed to take so long that nobody bothers. If someone could run it backward quickly, they could sign transactions as you.

"Subexponential" is the phrase that made people sit up. For most of the past 40 years, the best general attacks on elliptic curves have scaled exponentially with key size. That is the property that lets a 256-bit elliptic-curve key do the work of a far longer RSA key. A subexponential method for arbitrary curves, if it holds, changes how the problem is understood, even if it does nothing today.

And by Zhang's own estimate, it does nothing today. With the explicit constant he derives, the leading term at 256 bits works out to roughly 2^151 operations. He has said publicly that it is a theoretical result and that it does not beat Pollard's rho on a curve this size. Blockstream chief executive Adam Back called it of no practical concern for bitcoin, and Lightning Labs' Olaoluwa Osuntokun made the same point about Pollard's rho.

## Who has checked it

The unusual part is how the paper was made. Its notes credit OpenAI's Codex with much of the algorithm design, the mathematical arguments, the formal proofs and the writing. One write-up says the model was GPT 6.3 Astra running inside Codex; others name only Codex. The paper also carries an unusually blunt disclosure: as of this version, no part of it has been "both checked and understood by a human."

Machines have checked some of it. A proof written in Lean, a language that lets a computer verify each step of a mathematical argument, covers the weaker of the two main results, the one with an unspecified constant. Two external checkers accepted it, and developer Paul Miller, who went through the Lean files, said the proof appears real. The sharper result, with the explicit constant that produces the 2^151 figure, has no end-to-end formal proof. Computer scientist Scott Aaronson called the work a major advance on his blog while noting he had not verified the proofs himself.

Zhang's own account adds an odd footnote. OpenAI suspended his account on the morning of Dec. 15, before he released the paper, and has not said why. He later published from another account.

The timing made the paper land harder than its math alone would. On Dec. 5, OpenAI and Anthropic said their researchers had separately found weaknesses in some internet cryptography and described them as no immediate threat. On Dec. 6 the Ethereum Foundation told users of Tornado Cash and other tools built on the BN254 curve to withdraw funds, saying that curve should now be treated as insecure even against classical computers. On Dec. 16, foundation researcher Justin Drake said a seven-person team had found a much stronger attack that it has not published, and advised institutions holding more than $1 billion behind exposed public keys to consider moving it. Nobody has said whether those findings and Zhang's paper share any of the same mathematics.

## A third of ether already shows its keys

Whatever the paper turns out to be worth, it has pushed attention onto a simpler fact. A crypto address is a scrambled version of a public key, not the key itself. The full public key becomes visible on-chain the first time the address sends a transaction, and it stays visible forever. Any attack that works backward from a public key, quantum or classical, starts with those addresses.

On Ethereum, that is a large share of the money. An on-chain tally dated Dec. 16, which BlockBeats attributed to Glassnode, counted about 42 million ETH, 34.4% of supply, sitting in addresses whose public keys are already exposed. That is roughly one ether in every three. About 13 million ETH of it sits with exchanges, which move coins constantly and so reveal keys early. Bitcoin's version of the number is smaller as a share: Glassnode's October update put about 6.04 million BTC, roughly 30% of coins issued, in outputs with visible keys.

These are measures of exposure, not of theft. No one has shown a real key being recovered by Zhang's method, by the Ethereum Foundation's unpublished attack, or by a quantum machine. The foundation's own migration page tells ordinary holders there is nothing they need to do today.

## Who is moving, and when

The firms that hold the most keys are not waiting for the debate to settle. Coinbase said this week it is rotating its cryptographic keys and fast-tracking an upgraded vault that can handle several newer signature schemes. Head of cryptography Yehuda Lindell described the company as sprinting, while adding that nothing is doomed if the work is not done tomorrow. Coinbase, Tether, Circle, Ledger and more than a dozen other firms joined a Solana working group earlier this month whose plan targets March 31, 2027 for holders to start protecting balances with post-quantum signatures.

Ethereum's foundation has said it is in what it calls war mode and backs a first-quarter 2027 mainnet target for the Hegota upgrade, which is meant to start the chain's move to quantum-resistant accounts. Bitcoin is the slowest to change by design. Proposals such as BIP-360 remain drafts with no activation date, and a newer one built on hash-based signatures was submitted on Dec. 10.

Markets have priced the worry anyway. JPMorgan analysts this week described bitcoin positioning as extremely bearish, with short interest and put demand on BlackRock's iShares Bitcoin Trust at record highs. The bank expects broad agreement on a quantum-resistant upgrade to come once bitcoin developers file their draft proposals, which are due by the end of January.

That January deadline is the next date that will show whether bitcoin's developers can move at the speed the rest of the industry is now asking for.

*This article is for information only and is not investment advice.*

**Documents**
- [Kaiyi Zhang · Elliptic Curve Discrete Logarithms in L[1/2] Time (preprint)](https://hexagonmath.org/2612.02490v1)
