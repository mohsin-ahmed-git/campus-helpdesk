# Campus Computer Lab Help Desk

## 1. Design and why
A single HTML page with one stylesheet: easy to run, read and change. Reporting steps are numbered because they happen in order.

## 2. 200 and 404 requests
![200 request](200.png)

![404 request](404.png)

A 404 means the server received the request and replied that this one file does not exist. A server that is down could not reply at all. The page itself still loads with 200.

## 3. Data cleaning and query results
| Problem | Decision |
|---|---|
| Extra spaces in D202 type | Trimmed |
| Mixed capitals (desktop, active, printer, LAPTOP) | First letter capital |
| D203 appears twice | Kept one row: same device, type and location |
| Missing status in second D203 row | Used "Repair" from the matching row (assumption; staff should confirm) |

Repair: D203 (Printer, Lab A), D206 (Desktop, Bilal).
Counts: Desktop Active 1, Desktop Repair 1, Laptop Active 2, Printer Repair 1, Router Spare 1.
Spare: D205 (Router, Store).

## 4. Test cases
| Input | Predicted | Actual |
|---|---|---|
| 2 files (500, 1500 MB), 10 GB, 100 Mbps, 1 copy | 2000 MB, 160 s, fits | 2000.00 MB, 160.00 s, fits |
| File size -5 | Rejected, asks again | Rejected: "The value must be greater than zero." |

## 5. Cloud and virtual machine plan
- Local: the working spreadsheet, database and code.
- Cloud: a backup copy of the records in Google Drive (SaaS) and the code on GitHub (SaaS).
- Virtual machine: Linux in VirtualBox on a lab PC to practise commands safely. It runs locally, so it is not a hosted service. A rented cloud VM would be IaaS.

| Risk | Way to reduce it |
|---|---|
| File shared with the wrong people | View-only access to named people; remove it after use |
| Account is stolen | Strong unique password and two-step verification |
| Backup is lost or out of date | Regular backups and a test restore |

## 6. Problem, solution and improvement
Problem: the local server showed a list of my home folder instead of the help desk page, because I started it in the wrong folder.
Solution: I stopped it with Ctrl + C and started it again inside the helpdesk folder.
Improvement: add an online report form that saves to the database.
