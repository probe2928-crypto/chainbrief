---
title: Bitcoin quantum plan keeps today's signatures as US agencies urge a curve exit
date: 2026-12-31T21:29:00+09:00
category: Technology
author: Scott Park
region: US
summary: Bitcoin developers behind the Waystone post-quantum proposal will let wallets keep using the signature scheme bitcoin runs on today. Within hours, five U.S. agencies told organizations to move quickly off elliptic curves weaker than P-384, a group that by its wording takes in bitcoin's curve.
image: media/articles/2026-12-31-bitcoin-waystone-keeps-secp256k1-us-agencies-curve-warning.png
image_alt: Bitcoin Waystone graphic — Matt Corallo allowed standalone secp256k1 leaves at 20:41 UTC on Dec 30; three drafts, no BIP number or activation date. Two hours later five U.S. agencies set tiers: immediate mitigation for DSA, deprecated DH groups and pairing-based curves; replace quickly for prime-field curves other than P-384 and P-521, read by analysts as covering secp256k1; P-384 and P-521 not in the urgent group. Bitcoin rose about 7% to near 1,000 the same evening
image_note: AI-made graphic based on this article
---
For most of December, one question split the bitcoin developers working on quantum defenses: should a coin be spendable with nothing more than the 64-byte signature every wallet uses today? On Wednesday evening, at 20:41 UTC, Matt Corallo answered it. In a post on the Delving Bitcoin forum, he said the Waystone proposal would now allow standalone secp256k1 signatures, and that its authors were publishing draft code to match.

Two hours later, a participant in the same thread posted a link to a joint statement from five U.S. agencies. It told organizations to move quickly away from prime-field elliptic curves other than P-384 and P-521. Bitcoin's curve was not named. It also is not P-384 or P-521.

## Three weeks of argument over one leaf

Waystone builds on P2MR, short for Pay-to-Merkle-Root, a new kind of output first described in BIP 360. An output type is the lock a coin sits behind. P2MR lets that lock hold several spending paths, each in its own "leaf," and the debate has been about which signature schemes those leaves may use.

There are three candidates. The secp256k1 Schnorr signature bitcoin uses now is about 64 bytes, but a large enough quantum computer could break it. SHRINCS, a hash-based scheme built on SHA-256, is designed to survive quantum attack, at a cost: its signatures run from roughly 548 bytes to more than 5,000, dozens of times larger. In between sits Schnorr on P-521, a much bigger elliptic curve. It is still breakable by a powerful enough quantum machine, but it buys a wider margin against ordinary mathematical attacks.

When Waystone was unveiled in mid-December, every leaf had to include one of the stronger schemes. On Dec. 19, Bitcoin Core developer James O'Beirne put forward a rival draft called Hashstone. It treated SHRINCS as an optional backup key and let secp256k1 leaves stand on their own. Supporters of each plan spent the following days trading objections on the forum.

## What Corallo changed

Wednesday's revision closes most of that gap. Corallo wrote that a consensus change needs broad agreement, and that an output type demanding a stronger scheme in every leaf would not get it. Waystone, he said, will no longer drop secp256k1 entirely from its new output type.

The authors did not change their advice. They still strongly recommend that wallets adopt cryptography with a larger safety margin. The post refers to recent claims of real breakthroughs against elliptic-curve math, including possible faster-than-expected algorithms for the discrete-log problem that secp256k1 relies on. It calls those claims too new to judge, and says no known method yet beats the curve's 128-bit security level.

Three drafts went up on GitHub with the post. Wayscript extends Tapscript, bitcoin's scripting language, so it can check secp256k1, P-521 and SHRINCS signatures, alone or combined. Waystone defines the output type. A third document specifies Schnorr signatures on P-521. None has a BIP number yet, and none sets an activation method or date.

## The statement from Washington

The government document came out the same day. It was a follow-up from the Office of the Director of National Intelligence, the Office of the National Cyber Director, the National Security Agency, the Cybersecurity and Infrastructure Security Agency and the National Institute of Standards and Technology, four weeks after a Dec. 2 warning about mathematical findings from U.S. frontier research labs.

It sorts older algorithms into tiers. DSA, some deprecated Diffie-Hellman groups and pairing-based elliptic-curve schemes are marked for immediate mitigation. Prime-field curves other than P-384 and P-521 fall into the next group, to be replaced quickly, and the text names ECDH and ECDSA on P-256 and the Ed25519 signature scheme. Analysts at Symbolic Software, a cryptography firm, read that wording as covering secp256k1 too. P-384 and P-521 were left out of the urgent group, though not declared safe.

The statement opens by saying the government's assessment has not changed since Dec. 2. Reuters reported that officials described it as no sign of an escalating threat to encryption.

On the forum, reactions split along familiar lines. One developer said the statement added nothing new for exactly that reason. Corallo said he had always assumed 256-bit elliptic curves were materially weakened, and, in a remark Cointelegraph quoted, said building new wallets that rely only on such curves "would be a significant mistake."

## The critics who are still unhappy

Not everyone welcomed the compromise. One participant argued the risks are lopsided: if secp256k1 fails, coins behind standalone leaves are exposed, so the option should be an advanced setting rather than an ordinary choice. Another called the revision a pair of regrettable concessions.

A third objection is about addresses. If a P2MR output may or may not contain a secp256k1-only leaf, nobody looking at the address can tell whether the funds behind it would survive a break. One commenter suggested a separate segregated-witness version, or a marker bit, so quantum-safe outputs stay recognizable. A similar idea came up earlier in the thread: a distinct address format that rules out secp256k1 altogether.

Supporters answered that wallets, not the base protocol, should make that call, and that forcing a 548-byte-plus signature on everyone would never win the agreement a soft fork needs. A soft fork is a rule change that older software can still follow. In practice it activates only when miners and node operators broadly go along.

## A rally nobody tied to the code

Bitcoin jumped the same evening. It rose about 7% to just above $51,000, with an intraday high near $51,600, after trading around $48,000 earlier on Wednesday. CoinGlass data showed roughly $340 million to $350 million of bearish bets forcibly closed in 24 hours, more than four-fifths of all bitcoin liquidations in that window.

No developer or official linked the move to Waystone, and the Federal Reserve's December minutes landed in the same session. Bitcoin began 2026 at about $87,500 on Coinbase. Even after the bounce, it closes the year down more than 40%.

The quantum debate itself moves at a different speed. P2MR is a soft fork, and none of the three drafts has a number, a deployment plan or a target date. What comes next is review on GitHub and Delving Bitcoin, where the Hashstone camp has yet to say whether Wednesday's change is enough to fold the two proposals into one.

*This article is for information only and is not investment advice.*

**Documents**
- [Delving Bitcoin · Waystone updates (Matt Corallo, Dec. 30)](https://delvingbitcoin.org/t/waystone-updates/4108)
- [GitHub · BitcoinWaystone draft BIP: Waystone](https://github.com/BitcoinWaystone/bips/pull/2)
- [CISA · USG follow-up joint statement on post-quantum cryptography](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography)
