---
title: Coinbase calls its Christmas loss small. On-chain trackers count about $86 million
date: 2026-12-26T21:28:00+09:00
category: Exchanges
author: Scott Park
region: US
summary: A deposit-processing bug let someone pull company money out of Coinbase on Christmas morning. The exchange says customers were not touched and has given no figure, while blockchain analysts put the haul between $80 million and $87.5 million. Whether that counts as material is now a question for its securities filings.
image: media/articles/2026-12-26-coinbase-christmas-bug-small-loss-86-million.png
image_alt: Graphic of the Coinbase Christmas deposit bug. Tracker estimates of the loss: Cointegrity $87.5M, Onchain Lens about $86M, Lookonchain $85.6M, MLM Onchain about $80M; Coinbase gave no figure. About 1% of its roughly $8.6B cash; Bybit froze about $604K, under 1%. 8-K under Item 1.05 due four business days after a materiality decision; U.S. markets reopen Dec. 28
image_note: AI-made graphic based on this article
---
It was Christmas morning in Europe and not yet dawn on the U.S. East Coast when the money started leaving. Between roughly 11:07 and 12:39 UTC on Christmas Day, a cluster of wallets pulled about 210 withdrawals out of the exchange across four networks, according to a preliminary tally by the blockchain research outfit Cointegrity. By the time the last one cleared, Coinbase had already said something was wrong.

Jeff Lunglhofer, the company's chief security officer, wrote on X that a deposit-processing bug had been used to take "a small amount of our corporate cash." The company's support account said the flaw had been patched, that nobody got into Coinbase systems or user accounts, and that customer funds and corporate operations were unaffected. Lunglhofer also thanked colleagues for working on the problem on Christmas Day.

What Coinbase has not said is how much was taken. Asked for a number, it pointed reporters back to those posts.

## Three trackers, three totals

Outside analysts filled the gap within hours. The on-chain researcher MLM Onchain was first, estimating about $80 million, mostly in USDC with some cbBTC, Coinbase's wrapped version of bitcoin. Lookonchain followed with roughly $85.6 million and traced the proceeds as they were swapped into 42,454 ETH and 18.68 million DAI, a dollar-pegged token that no single company can freeze. A separate count from Onchain Lens linked about 80 addresses to some $86 million in transfers.

Cointegrity's figure is the highest: about $87.5 million, ending up in 44 wallets. As of early Saturday UTC, it said, those wallets held roughly 43,400 ETH and the same 18.68 million DAI.

None of these numbers comes from Coinbase. They measure money that moved from Coinbase-controlled addresses to wallets the analysts tie to one actor. Coinbase has not confirmed that link, and the totals differ because each tracker drew its circle around a slightly different set of addresses.

For scale, $86 million is about five times what the Turkish exchange Paribu and the Butter Network bridge lost combined this week. It is also small next to Coinbase itself. The company's latest quarterly report showed about $8.6 billion in cash and cash equivalents at the end of September, so the high-end estimate works out to roughly 1% of that pile.

## Why "deposit bug" is a familiar phrase

Coinbase has released no technical detail, and it is not required to describe one publicly while it is still chasing the money. The phrase itself has a history, though.

A deposit bug, in plain terms, is a flaw that makes an exchange think money has arrived when it has not, or credits more than arrived. The user's balance goes up. The user then withdraws real coins against that inflated balance, and the exchange pays out of its own reserves.

Kraken ran into the same class of problem in June 2024, when security researchers at CertiK found they could credit funds that had never landed and pulled out about $3 million before returning it. Smaller platforms have lost money the same way. Cointegrity listed four ways Coinbase's bug might have worked, from a deposit counted twice to a fake one counted once, and said the on-chain record alone cannot tell them apart.

That distinction matters to customers less than it might seem. Because the exchange's own cash covered the withdrawals, user balances should not change. Coinbase holds customer assets separately from its corporate money, and so far nothing suggests that wall was breached.

## The first freeze covers under 1%

The pursuit is slow. Most of the proceeds sit in ETH and DAI, neither of which has an issuer that can blacklist an address. Cointegrity said another monitoring service saw no USDC or cbBTC blacklisting in the first 17 hours, which suggests the attacker moved out of freezable tokens quickly.

One piece did get caught. Bybit has frozen about 604,000 USDC that wallets tied to the attacker had sent to six of its deposit addresses in 17 transfers, according to Darcy, an investigator at the security firm Salus, who asked for the freeze. The money was spread across Ethereum, Base, Arbitrum and Optimism. Measured against the trackers' estimates, it is less than one cent on the dollar.

Coinbase says it is going after the people responsible and trying to recover the funds. It has not said whether law enforcement is involved.

## A filing clock that has not started yet

Here the story moves from blockchains to securities law. Coinbase is a Nasdaq-listed company in the S&P 500, which puts it under the SEC's cybersecurity disclosure rule adopted in 2023.

That rule has a specific trigger. If a company decides a cyber incident is material, it must file a Form 8-K under Item 1.05 within four business days of that decision. The clock runs from the materiality call, not from discovery, and the rule says the call must be made without unreasonable delay. The filing has to describe the nature, scope and timing of the incident and its likely effect on the company's finances. It does not have to include technical details that would hamper the response.

Coinbase has used this item before. In May 2025 it filed an 8-K after rogue overseas support contractors were bribed into leaking customer data, and it estimated the cost of that episode at $180 million to $400 million, most of it for reimbursing customers who were tricked into handing over money. That incident touched about 69,000 people.

This one is different in two ways that cut against a filing. No customer data or customer money is involved, by the company's account, and the estimated loss is around 1% of its cash. Coinbase's own wording, "small," reads like a company that does not expect to call it material.

The counter-argument is mostly about what the number does not show. Investors weigh how a loss happened, not only its size. A bug in the code that credits deposits sits close to the core of what an exchange does, and some shareholders will want to know whether the flaw existed for weeks or minutes, and whether anything similar is still out there. Coinbase can answer those questions in an 8-K, in its annual report, or not at all if it keeps the incident below the materiality line.

Nothing has been filed so far. Christmas fell on a Friday, and the SEC's business-day count skips the weekend.

## The next prints

Bybit's freeze is unlikely to be the last attempt at recovery, but the bulk of the money is in assets nobody can switch off. Trackers will watch whether the 44 wallets start moving ETH toward mixers or bridges, the usual next step for stolen funds.

Coinbase stock last traded on Christmas Eve, before any of this. U.S. markets reopen on Monday, Dec. 28, which will be the first chance for shareholders to put a price on the word "small."

*This article is for information only and is not investment advice.*

**Documents**
- [SEC · Cybersecurity risk management and incident disclosure, compliance guide](https://www.sec.gov/corpfin/secg-cybersecurity)
- [Coinbase Global · Form 10-Q for the quarter ended Sept. 30, 2026](https://www.sec.gov/Archives/edgar/data/1679788/000167978826000122/coin-20260930.htm)
