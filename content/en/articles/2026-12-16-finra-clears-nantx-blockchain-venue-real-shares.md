---
title: FINRA clears NantX to run a blockchain venue for real NYSE and Nasdaq shares
date: 2026-12-16T21:34:00+09:00
category: Exchanges
author: Scott Park
region: US
summary: Nant Global Finance, co-founded by Los Angeles Times owner Patrick Soon-Shiong, says FINRA has approved its plan for a blockchain trading system that moves actual listed shares, not tokens that point to them. It still needs its SEC filing to take effect before a planned first-quarter start.
image: media/articles/2026-12-16-finra-clears-nantx-blockchain-venue-real-shares.png
image_alt: NantX versus OKXICE graphic — FINRA approved NantX's plan to trade the share itself on a blockchain subledger of the issuer's register, with real-time USD settlement, but its Form ATS-N must take effect before trading. OKXICE trades tokens entitled to broker-held shares under the SEC innovation exemption and opened Nov. 23 with six stocks; of the original 62 names, 56 issuers objected within the 30-day window
image_note: AI-made graphic (summary of article)
---
A Nasdaq-listed share traded on NantX would carry the same CUSIP number, the same vote and the same dividend as the one sitting in a brokerage account today. That is the pitch Nant Global Finance put out on Tuesday, Dec. 15, when it said the Financial Industry Regulatory Authority had approved its application to run an alternative trading system for national market system stocks on a blockchain.

The company behind it is a Delaware holding firm co-founded by Patrick Soon-Shiong, the ImmunityBio executive chairman who owns the Los Angeles Times. Its broker-dealer subsidiary, NantX Global Capital, LLC, previously traded under the name Arkonis Capital. NantX plans to open in the first quarter of 2027, but only once its Form ATS-N, the disclosure document any trading system handling listed stocks must file with the Securities and Exchange Commission, becomes effective. That has not happened yet.

So nobody can trade on it this week. What FINRA cleared is the operator's plan, and the plan is unusual.

## The share stays where it already is

Most of the "tokenized stock" trading that has appeared in the United States this year works by wrapping. A broker holds an ordinary share in custody and issues a token that represents a claim on it. The token moves on a blockchain; the share does not.

NantX describes a different route. An investor converts eligible shares into digital form through an ordinary deposit or withdrawal in the Direct Registration System, the book-entry service run by the Depository Trust & Clearing Corporation that lets shareholders hold stock directly on an issuer's register. A Nant-owned transfer agent, BlockAgent, keeps a blockchain subledger of the issuer's master shareholder file, working as a co-agent alongside the company's existing transfer agent. Holders can convert back at any time, according to the company.

Mohit Bhansali, Nant's head of transfer agent services, summed up the design in the release: the share "never leaves the issuer's books."

Trades on NantX are pre-funded and settle in U.S. dollars in real time, the company says. For comparison, most U.S. stock trades settle one business day after the trade, the T+1 cycle the industry moved to in May 2024. NantX has not said which blockchain it uses; its software was built by Horizon Fintex, another firm in the Nant group. Brokers would reach the venue through their own branded apps or an API.

Two details show how closely the design hugs existing equity rules. NantX built a "Limit-Reprice" order type meant to keep it within Regulation NMS, the rulebook that requires trades to respect the best prices quoted elsewhere. And it will not allow naked short selling. Short sales will need a pre-borrow, but only after that function wins its own regulatory approval, so for now the venue will be long-only.

Nant says it holds three registered broker-dealers, two transfer agents and 65 blockchain patents. It is already taking applications from issuers. It has not said whether a company has to sign up before its stock can trade there.

## A different path from OKXICE

The comparison that matters is with OKXICE, the venue OKX runs with Intercontinental Exchange, the owner of the New York Stock Exchange.

OKXICE opened on Nov. 23 under the SEC's innovation exemption, a five-year relief the commission issued on Sept. 17 that runs to Sept. 17, 2031. Under that exemption, a venue that wants to trade third-party tokens of a company's stock must notify the company in writing. The company then has 30 days to object, and an objection keeps that stock off the venue. Silence lets trading go ahead.

Most companies did object. Counts differ by source: CNBC and CoinDesk tallied 56 of the original 62 names, about nine in ten, while a later OKX notice ran the total to 67. Apple, Nvidia, Tesla, Microsoft and JPMorgan Chase are among them. OKXICE opened with six stocks, all of them crypto-linked: Coinbase, Circle, Robinhood, Strategy, BitGo and Securitize. It has confirmed 113 assets for a phased rollout, 59 of them Direxion ETFs. Its tokens are entitlements to shares a broker-dealer holds one-for-one.

Nant's release sets NantX against venues relying on that limited exemption. Its argument is that a share recorded on the issuer's own register, rather than a token issued by a third party, gives companies less reason to object and gives holders the full legal package of ownership.

## What could still slow it down

The "first" label deserves a caution. Nant's own release says NantX is expected to be the first NMS trading system built for digital asset securities once its filing becomes effective. Several outlets dropped that condition and reported it as first outright.

Liquidity is the larger unknown. A stock converted into NantX's digital form trades only with other converted shares, so prices there depend on how many holders and brokers bother to make the switch. Converting through the registration system also takes the share out of the broker-held pool where most retail stock now sits. Nant has named no launch brokers.

The regulatory ground is moving at the same time. SEC Chairman Paul Atkins told the agency's Investor Advisory Committee on Dec. 3 that he expects staff to move quickly on formal rulemaking for onchain trading in the coming months, beyond the exemption. Five days later the SEC proposed changes to broker-dealer rules that would let a single registered firm hold ordinary securities, tokenized securities and non-security crypto assets for customers. The same proposal would set a 2% capital haircut on payment stablecoins that comply with the GENIUS Act.

Politics may change the pace. Democrats take control of Congress in January, and the market-structure bill known as the CLARITY Act remains stalled. Rules the SEC finishes before then would face a new set of overseers, not a new law.

For now, the bottleneck is a filing at the SEC. NantX's Form ATS-N has to take effect before the first trade, and the company is aiming for that to happen before the end of March 2027.

*This article is for information only and is not investment advice.*
