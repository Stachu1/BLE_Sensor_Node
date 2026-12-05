# BOM cost estimate at 1,000 units

Prices read on 2026-12-02 in DKK, excluding VAT, from DigiKey (digikey.dk) and Octopart. BOM only: no
assembly, test, enclosure or shipping.

## Summary

| Board | DigiKey only | Best authorised distributor |
|---|---|---|
| BSN-N52-A (nRF52805, CR1632) | 33.06 DKK (about EUR 4.43) | 26.65 DKK (about EUR 3.57) |
| BSN-C23-B (CC2340R5, CR2032) | 37.43 DKK (about EUR 5.02) | 33.27 DKK (about EUR 4.46) |

EUR at 7.46 DKK/EUR.

## Method

- **Buy quantity** per line = qty per board x 1,000. The unit price is the cheapest way to buy at least that
  many: the cut tape (CT) break at or below the quantity, or a full reel (TR) when the reel costs less in total.
- **DigiKey only:** DigiKey price for the part number in the KiCad CSV (or the generic part below where the CSV has
  none). The unit price links to the DigiKey search for the part number.
- **Best authorised:** lowest 1,000-unit price on Octopart from an authorised distributor with enough stock
  (DigiKey, Mouser, Farnell, RS, TME, Arrow, Avnet, Future, Onlinecomponents). Brokers and marketplace sellers
  (UnikeyIC, CoreStaff, Win Source, Utech, TLC, DigiKey Marketplace) are left out. Offers with a minimum order
  above the need are only used when the total is still lower. The MPN links to the Octopart search.
- Octopart shows the first five offers per part, so cheaper offers may exist under "Show All".
- PCB and coin cell prices are assumptions given for this estimate, not quotes.

## BSN-N52-A

BOM from [`N52/BSN-N52.csv`](N52/BSN-N52.csv). The MIFA antenna is printed and the Tag-Connect is a footprint
only, so neither has a cost.

| Ref | Qty | Value | MPN | DigiKey unit | DigiKey break | DigiKey /board | Best unit | Best source | Best /board | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| U2 | 1 | nRF52805 | [NRF52805-CAAA-R](https://octopart.com/search?currency=DKK&q=NRF52805-CAAA-R) | [13.813](https://www.digikey.dk/en/products/result?keywords=4823-NRF52805-CAAA-RCT-ND) | CT 1000 | 13.813 | 10.388 | Mouser | 10.388 | Mouser 1000 break, 9,350 in stock |
| U1 | 1 | HDC2010 | [HDC2010YPAR](https://octopart.com/search?currency=DKK&q=HDC2010YPAR) | [8.362](https://www.digikey.dk/en/products/result?keywords=296-47774-1-ND) | CT 1000 | 8.362 | 6.536 | Arrow | 6.536 | 1,334 in stock |
| BT1 | 1 | CR1632 holder | [A-BAT-CH-C6-EA-CSR1](https://octopart.com/search?currency=DKK&q=A-BAT-CH-C6-EA-CSR1) | [2.175](https://www.digikey.dk/en/products/result?keywords=123-A-BAT-CH-C6-EA-CSR1CT-ND) | TR 800 break | 2.175 | 2.175 | DigiKey | 2.175 | Onlinecomponents 1.689 at 1000, 0 in stock |
| C2 | 1 | 47u 0805 | [GMC21X5R476M6R3NT](https://octopart.com/search?currency=DKK&q=GMC21X5R476M6R3NT) | [1.888](https://www.digikey.dk/en/products/result?keywords=4713-GMC21X5R476M6R3NTCT-ND) | CT 500 | 1.888 | 1.888 | DigiKey | 1.888 | only authorised stock found |
| X1 | 1 | 32 MHz | [ECS-320-8-37B-CKY-TR](https://octopart.com/search?currency=DKK&q=ECS-320-8-37B-CKY-TR) | [1.613](https://www.digikey.dk/en/products/result?keywords=50-ECS-320-8-37B-CKY-TRCT-ND) | TR 1000 | 1.613 | 1.271 | Avnet | 1.271 | MOQ 1K |
| L3 | 1 | 10uH 0603 | [LQM18DN100M70L](https://octopart.com/search?currency=DKK&q=LQM18DN100M70L) | [0.667](https://www.digikey.dk/en/products/result?keywords=490-LQM18DN100M70LCT-ND) | CT 1000 | 0.667 | 0.351 | RS | 0.351 | RS 1,000 in stock, TME 0.426 with 47k |
| L1 | 1 | 8.2nH | [LQW15AN8N2G80D](https://octopart.com/search?currency=DKK&q=LQW15AN8N2G80D) | [0.603](https://www.digikey.dk/en/products/result?keywords=490-18131-1-ND) | CT 1000 | 0.603 | 0.588 | Arrow | 0.588 | Verical 0.213 but only 1,197 in stock |
| L2 | 1 | 4.7nH | [LQW15AN4N7G80D](https://octopart.com/search?currency=DKK&q=LQW15AN4N7G80D) | [0.603](https://www.digikey.dk/en/products/result?keywords=490-16635-1-ND) | CT 1000 | 0.603 | 0.597 | Farnell | 0.597 |  |
| C5 | 1 | 2.2u 0402 | [C1005X5R1V225K050BC](https://octopart.com/search?currency=DKK&q=C1005X5R1V225K050BC) | [0.356](https://www.digikey.dk/en/products/result?keywords=445-9028-1-ND) | CT 500 | 0.356 | 0.353 | Farnell | 0.353 | the rev A order used GRM155C80J225KE95D, 0.181 at DigiKey |
| C8 | 1 | 1u 0402 | [CC0402KRX5R6BB105](https://octopart.com/search?currency=DKK&q=CC0402KRX5R6BB105) | [0.346](https://www.digikey.dk/en/products/result?keywords=311-1439-1-ND) | CT 500 | 0.346 | 0.197 | RS | 0.197 |  |
| C1 | 1 | 0.5p | [GJM1555C1HR50WB01D](https://octopart.com/search?currency=DKK&q=GJM1555C1HR50WB01D) | [0.239](https://www.digikey.dk/en/products/result?keywords=490-11250-1-ND) | CT 500 | 0.239 | 0.184 | TME | 0.184 |  |
| C3,C4 | 2 | 12p | [CC0402JRNPO9BN120](https://octopart.com/search?currency=DKK&q=CC0402JRNPO9BN120) | [0.102](https://www.digikey.dk/en/products/result?keywords=311-1016-1-ND) | CT 500 | 0.204 | 0.071 | Farnell | 0.142 |  |
| C6,C7,C10 | 3 | 100n 0402 | [GRM155R71C104KA88D](https://octopart.com/search?currency=DKK&q=GRM155R71C104KA88D) | [0.064](https://www.digikey.dk/en/products/result?keywords=GRM155R71C104KA88D) | CT 500 | 0.193 | 0.009 | RS | 0.027 | no part number in the CSV, assumed |
| C9 | 1 | 100p | [CC0402JRNPO9BN101](https://octopart.com/search?currency=DKK&q=CC0402JRNPO9BN101) | [0.090](https://www.digikey.dk/en/products/result?keywords=311-1024-1-ND) | CT 500 | 0.090 | 0.046 | RS | 0.046 |  |
| **Components** | | | | | | **31.15** | | | **24.74** | |
| PCB | 1 | | | | | 0.25 | | | 0.25 | assumed, ENIG |
| CR1632 cell | 1 | | | | | 1.66 | | | 1.66 | assumed |
| **BOM per board** | | | | | | **33.06** | | | **26.65** | |

## BSN-C23-B

BOM from [`C23/BSN-C23.csv`](C23/BSN-C23.csv), production build:

- One 100 uF bulk cap (C5). C6 not fitted.
- No pin headers (J1, J4). D1 and its resistor R2 not fitted (DNP in the rev B population).
- J2 (MM8130 test connector) and R1 (0 R supply link) kept as on the board. Leaving J2 out saves 1.28 DKK
  but needs a 0 R or a track in its place.
- The parts the CSV takes from the AX in-house stock (no MPN) are priced as the generic parts listed.
- The IFA antenna is printed and J3 (Tag-Connect) is a footprint only.

| Ref | Qty | Value | MPN | DigiKey unit | DigiKey break | DigiKey /board | Best unit | Best source | Best /board | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| U1 | 1 | CC2340R5 | [CC2340R52E0RGER](https://octopart.com/search?currency=DKK&q=CC2340R52E0RGER) | [13.823](https://www.digikey.dk/en/products/result?keywords=296-CC2340R52E0RGERCT-ND) | CT 1000 | 13.823 | 12.481 | Mouser | 12.481 | 4,959 in stock |
| U2 | 1 | HDC2010 | [HDC2010YPAR](https://octopart.com/search?currency=DKK&q=HDC2010YPAR) | [8.362](https://www.digikey.dk/en/products/result?keywords=296-47774-1-ND) | CT 1000 | 8.362 | 6.536 | Arrow | 6.536 | 1,334 in stock |
| BT1 | 1 | CR2032 holder | [A-BAT-CH-C8-EA-ZSR3](https://octopart.com/search?currency=DKK&q=A-BAT-CH-C8-EA-ZSR3) | [2.750](https://www.digikey.dk/en/products/result?keywords=123-A-BAT-CH-C8-EA-ZSR3CT-ND) | TR 1000 | 2.750 | 2.750 | DigiKey | 2.750 | DigiKey has 353 in stock, the others 0 |
| C5 | 1 | 100u 0805 | [GRM21BR60J107ME15K](https://octopart.com/search?currency=DKK&q=GRM21BR60J107ME15K) | [2.507](https://www.digikey.dk/en/products/result?keywords=490-GRM21BR60J107ME15KCT-ND) | CT 500 | 2.507 | 2.507 | DigiKey | 2.507 | TME 1.734 at MOQ 1K, 0 in stock. Rev B was built with CL21A107MQYNNWE, 3.235 at DigiKey |
| X1 | 1 | 48 MHz | [ECS-480-8-33B-CWN-TR3](https://octopart.com/search?currency=DKK&q=ECS-480-8-33B-CWN-TR3) | [2.116](https://www.digikey.dk/en/products/result?keywords=50-ECS-480-8-33B-CWN-TR3CT-ND) | CT 1000 | 2.116 | 1.970 | Farnell | 1.970 | 2,765 in stock |
| J2 | 1 | MM8130 RF switch | [MM8130-2600RA2](https://octopart.com/search?currency=DKK&q=MM8130-2600RA2) | [1.278](https://www.digikey.dk/en/products/result?keywords=490-4981-1-ND) | CT 1000 | 1.278 | 1.278 | DigiKey | 1.278 | Avnet 0.933 at MOQ 2K costs more in total |
| C1,C10 | 2 | 10u 0603 | [CL10A106KP8NNNC](https://octopart.com/search?currency=DKK&q=CL10A106KP8NNNC) | [0.356](https://www.digikey.dk/en/products/result?keywords=CL10A106KP8NNNC) | CT 500 | 0.711 | 0.356 | DigiKey | 0.711 | AX 27204 on the board, generic part assumed |
| L2 | 1 | 1.6nH | [LQG15WZ1N6B02D](https://octopart.com/search?currency=DKK&q=LQG15WZ1N6B02D) | [0.676](https://www.digikey.dk/en/products/result?keywords=490-LQG15WZ1N6B02DCT-ND) | CT 1000 | 0.676 | 0.676 | DigiKey | 0.676 | Mouser 0.680 |
| L4 | 1 | 10uH 0603 | [LQM18DN100M70L](https://octopart.com/search?currency=DKK&q=LQM18DN100M70L) | [0.667](https://www.digikey.dk/en/products/result?keywords=490-LQM18DN100M70LCT-ND) | CT 1000 | 0.667 | 0.351 | RS | 0.351 | AX 73170 on the board, same part as N52 L3 assumed |
| L1 | 1 | 2.8nH | [LQW15AN2N8G80D](https://octopart.com/search?currency=DKK&q=LQW15AN2N8G80D) | [0.603](https://www.digikey.dk/en/products/result?keywords=490-LQW15AN2N8G80DCT-ND) | CT 1000 | 0.603 | 0.603 | DigiKey | 0.603 | Mouser 0.605 |
| L3 | 1 | 6.8nH | [LQW15AN6N8G80D](https://octopart.com/search?currency=DKK&q=LQW15AN6N8G80D) | [0.603](https://www.digikey.dk/en/products/result?keywords=490-14714-1-ND) | CT 1000 | 0.603 | 0.558 | TME | 0.558 | 1,984 in stock |
| C13 | 1 | 1u 0402 | [CC0402KRX5R6BB105](https://octopart.com/search?currency=DKK&q=CC0402KRX5R6BB105) | [0.346](https://www.digikey.dk/en/products/result?keywords=311-1439-1-ND) | CT 500 | 0.346 | 0.197 | RS | 0.197 | AX 27730 on the board, generic part assumed |
| C2,C3,C4,C11,C12,C14,C15 | 7 | 100n 0402 | [GRM155R71C104KA88D](https://octopart.com/search?currency=DKK&q=GRM155R71C104KA88D) | [0.035](https://www.digikey.dk/en/products/result?keywords=GRM155R71C104KA88D) | TR 10k reel | 0.243 | 0.009 | RS | 0.063 | AX 27726 on the board. DigiKey: one 10k reel is cheaper than 7k cut tape |
| C8,C9 | 2 | 1.5p | [GJM1555C1H1R5BB01D](https://octopart.com/search?currency=DKK&q=GJM1555C1H1R5BB01D) | [0.156](https://www.digikey.dk/en/products/result?keywords=490-8087-1-ND) | CT 500 | 0.313 | 0.127 | Arrow | 0.254 | 15,212 in stock |
| C7 | 1 | 15p | [GJM1555C1H150FB01D](https://octopart.com/search?currency=DKK&q=GJM1555C1H150FB01D) | [0.227](https://www.digikey.dk/en/products/result?keywords=490-11191-1-ND) | CT 500 | 0.227 | 0.164 | TME | 0.164 | 9,993 in stock |
| R3,R4 | 2 | 100k 0402 | [RC0402FR-07100KL](https://octopart.com/search?currency=DKK&q=RC0402FR-07100KL) | [0.038](https://www.digikey.dk/en/products/result?keywords=RC0402FR-07100KL) | CT 1000 | 0.077 | 0.031 | RS | 0.062 | AX 201003 on the board, generic part assumed |
| R5,R6 | 2 | 4.7k 0402 | [RC0402FR-074K7L](https://octopart.com/search?currency=DKK&q=RC0402FR-074K7L) | [0.038](https://www.digikey.dk/en/products/result?keywords=RC0402FR-074K7L) | CT 1000 | 0.077 | 0.031 | RS | 0.062 | AX 204701 on the board, generic part assumed |
| R1 | 1 | 0R 0402 | [ERJ-2GE0R00X](https://octopart.com/search?currency=DKK&q=ERJ-2GE0R00X) | [0.041](https://www.digikey.dk/en/products/result?keywords=P0.0JCT-ND) | CT 1000 | 0.041 | 0.034 | TME | 0.034 |  |
| **Components** | | | | | | **35.42** | | | **31.26** | |
| PCB | 1 | | | | | 0.75 | | | 0.75 | assumed, 3x the N52 board (about 2.9x the area of its bounding square) |
| CR2032 cell | 1 | | | | | 1.26 | | | 1.26 | assumed |
| **BOM per board** | | | | | | **37.43** | | | **33.27** | |
