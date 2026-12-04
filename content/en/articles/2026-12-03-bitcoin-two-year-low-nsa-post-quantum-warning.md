---
title: Bitcoin hits two-year low after NSA urges a faster post-quantum switch
date: 2026-12-03T21:30:00+09:00
category: Markets
author: Scott Park
region: US
summary: A warning aimed at U.S. national security systems, backed by eight of the biggest tech companies, knocked bitcoin more than 10% to around $52,000 on Thursday. The government said the threat is not immediate, and nobody has said bitcoin's signatures are broken. What the sell-off exposed is how far bitcoin's own upgrade still has to go.
image: media/articles/2026-12-03-bitcoin-two-year-low-nsa-post-quantum-warning.png
image_alt: Bitcoin quantum-exposure graphic — about 6.04 million BTC, roughly 30% of all coins issued, sit in outputs with public keys already exposed (Glassnode, Oct. update): 1.92 million by design (early P2PK, some Taproot) and 4.12 million through habits such as address reuse. Bitcoin fell more than 10% to around $52,000, $1.8 billion of futures were liquidated in 24 hours, about nine in ten longs, and BIP-360 is a draft with no activation date
image_note: AI-made graphic (summary of article)
---

Four bitcoin wallets that had not moved since about 2009 woke up on Thursday. Each sent 50 BTC, a full early mining reward, to a newer type of address. By the time Whale Alert flagged the transfers, bitcoin was already falling hard, and traders read the old coins moving as one more reason to sell.

Bitcoin dropped more than 10% in a day and traded around $52,000 in European hours, its lowest level since the second half of 2024. Glassnode data cited by CoinDesk put the price below bitcoin's realized price, about $52,900, which is the average cost at which every coin last changed hands. Ether fell to roughly $1,510 to $1,540. About $1.8 billion of leveraged futures positions were liquidated in 24 hours, around nine in ten of them bets on higher prices, and roughly $100 billion came off the total value of the crypto market.

The trigger was not a hack, a court ruling or a Fed decision. It was a cybersecurity notice from the U.S. National Security Agency.

## A warning written for government networks

On Wednesday, Dec. 2, the NSA said that "frontier" artificial intelligence companies had reported findings that affect the security of some cryptography now in use. It told the owners, operators and vendors of U.S. national security systems to speed up their move to post-quantum cryptography, the new family of algorithms built to survive attacks from future quantum computers. The NSA did not say which algorithms the findings touch.

A joint statement followed from the NSA, the Cybersecurity and Infrastructure Security Agency and the White House Office of the National Cyber Director. It said the advances "do not present an immediate and widespread threat" to that cryptography, but urged organizations to adopt the post-quantum standards published by the National Institute of Standards and Technology as soon as they can. It also repeated a long-standing worry: adversaries are collecting encrypted data today in the hope of decrypting it later.

Early in Asian trading on Thursday, eight companies put their names behind the guidance: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. That list did more damage than the NSA notice. A government advisory about classified networks is easy for traders to shrug off. The same message signed by the firms that run most of the world's cloud computing is harder to ignore.

Then Cloudflare chief executive Matthew Prince posted on X that his company had been briefed on something serious. He told users to assume that anything relying on RSA or elliptic-curve cryptography was affected. Elliptic-curve signatures are what bitcoin uses to prove who owns a coin. Prince gave no details about who briefed Cloudflare or what had been found, and a few hours later he posted that this was no longer a drill. No attack on RSA or elliptic curves has been made public.

The research that has been made public points somewhere else. Earlier in the week, Anthropic published work on a theoretical attack against the lattice mathematics underneath two of the new post-quantum standards, and said the results have no practical consequences for systems in use today. Outside cryptographers quoted by Reuters agreed it had little real-world impact.

## Where bitcoin is exposed

Bitcoin's exposure to a quantum attack depends on one detail: whether a coin's public key is visible on the blockchain. A public key is like an account number that anyone can see. The private key, which signs transactions, is meant to be impossible to work out from it. A large enough quantum computer would make that calculation possible.

Most modern addresses show only a scrambled version, or hash, of the public key until the coins are spent. That gives some protection. The oldest coins are different. Bitcoin from the first years of the network, including the roughly 1 million BTC often attributed to Satoshi Nakamoto, sits in an early format that puts the full public key on the chain. So do coins in addresses that have been reused.

Glassnode tried to measure this in a study it updated in October. It counted about 6.04 million BTC, roughly 30% of all coins issued, sitting in outputs whose public keys are already exposed. About 1.92 million BTC of that is exposed by design, through early pay-to-public-key outputs and some newer Taproot outputs. The other 4.12 million BTC is exposed through habits such as address reuse and the way some custodians manage wallets. At Thursday's price, the full 6 million coins are worth a little over $300 billion.

That is why Thursday's four old wallets drew attention. Moving coins from an old format to a new one is exactly what a cautious holder would do. It could also be what an attacker would do with stolen keys. Euronews noted that the transfers by themselves prove nothing either way.

## Six million coins and no upgrade date

The industry response came fast and mostly said the same thing. Binance co-chief executive Yi He wrote on X that recent advances pose no immediate threat to Bitcoin, Ethereum or other major networks, and called for a cross-industry discussion on quantum readiness. Coinbase chief executive Brian Armstrong said the exchange had been preparing for years and its system upgrades were already under way. CoinShares research head James Butterfill said in a note that breaking bitcoin's signatures would need more than 1,200 fully error-corrected qubits, against a few dozen today. Elon Musk said bitcoin was safe, adding "for now."

Not everyone sold. Algorand's token rose about 17% as traders hunted for projects that market themselves as quantum-resistant.

The harder question is about bitcoin's own timetable, and here the answer is thin. The leading proposal, BIP-360, would add a new output type that removes the Taproot shortcut which exposes a public key. It is a draft. It does not add post-quantum signatures, it does not move existing coins, and it has no activation date. Any change to bitcoin's rules needs broad agreement among developers, miners, exchanges and users, and past soft forks have taken years.

Others have set dates. Cloudflare said in April that it aims to be fully post-quantum secure by 2029. Ripple has published a plan to harden the XRP Ledger by 2028. Bitcoin has a mailing-list debate.

## The Fed is the next test

The quantum scare landed on a market that was already weak. Bitcoin had traded above $60,000 earlier in the week, and traders are betting the Federal Reserve will raise rates at its Dec. 8-9 meeting: CF Benchmarks data put the odds of a quarter-point hike near 90% and a half-point move near 10%.

There was one bright spot in the data before the drop. U.S. spot bitcoin ETFs took in about $190 million on Wednesday, according to Farside Investors, ending a 10-session run of outflows that had pulled out about $4.2 billion. BlackRock's IBIT accounted for about $221 million of the inflow. Thursday's flow numbers will show whether that buying held up through the sell-off.

The next hard data point arrives Friday with the November U.S. jobs report. The Fed announces its decision on Wednesday, Dec. 9.

*This article is for information only and is not investment advice.*

**Documents**
- [Glassnode · Measuring Bitcoin's Quantum-Exposed Supply](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/)
- [Cloudflare · Post-quantum roadmap](https://blog.cloudflare.com/post-quantum-roadmap/)
