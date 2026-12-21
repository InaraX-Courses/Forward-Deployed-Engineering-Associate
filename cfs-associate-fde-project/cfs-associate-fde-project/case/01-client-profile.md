# 01 Client profile: Crescent Freight Services (CFS)
> **Fictional case.** Crescent Freight Services, its people, systems, numbers and data are invented for this course. Never use real client data or credentials in this project.

## Who CFS is
CFS is a freight forwarder and customs broker in a port city. It has 45 staff, including 11 declaration clerks, and handles about **900 import shipments a month**: 60% by sea container and 40% by air. For every shipment CFS prepares a **customs declaration** and submits it on the customs authority's web portal, TradeGate. When customs clears the shipment, the client collects the goods.

## How CFS makes money
CFS charges a fee per shipment. It also pays some costs itself. The main one is **demurrage**: after five free days a sea container sits at the port, the shipping line charges 45 US dollars a day. When a delay is caused by CFS's own mistake, CFS pays the demurrage. When it is caused by the client, the client pays.

## What is going wrong
Clients say clearance takes too long. Two clients left this year and both gave that as the reason. The Managing Director believes customs is slow. Nobody has measured where the time goes.

## The documents behind every shipment
Each shipment arrives as four documents: a **commercial invoice**, a **packing list**, a **bill of lading** or air waybill, and often a **certificate of origin**. They arrive in a shared mailbox as typed PDFs, scans and phone photos, in English, Arabic and Chinese. A clerk reads them, types the figures into the declaration (invoice value, currency, gross weight, country of origin and the tariff code, called the HS code) and submits it.

## How a shipment is handled today
1. The documents arrive in the shared mailbox.
2. A clerk picks up the oldest shipment first. This can be one to three days after arrival.
3. The clerk checks that all documents are present. If something is missing, the clerk emails the client and waits.
4. The clerk prepares the declaration in ClearTrack (CFS's shipment system) and then retypes it into TradeGate.
5. Customs reviews it. If it finds a mismatch (for example between the invoice and the packing list) it rejects the declaration with a reason.
6. The clerk fixes it and submits again. Each rejection adds days.
7. When customs clears the shipment, the client collects the goods.

## Your engagement
You are a Forward Deployed Engineer (FDE) from a partner firm. CFS has asked you to find the real problem and, if it makes sense, build something small that fixes it. You will go through discovery, design, a small first version, a pilot and a handover. In this project you complete the thinking and documents for each stage.
