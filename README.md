# BriarUHack Draft 

Welcome to my project! This is a full-stack, native Python vulnerable web application designed for cybersecurity training, but honestly, it's mostly just me having fun combining coding and hockey. 

Huge prime fan here. I built this entirely from scratch—pure TCP sockets, SQLite, and vanilla JavaScript. No external web frameworks, no shortcuts, just pure raw code. 

Oh, and yes, Justin once played hockey so that counts, okay? Don't judge my draft picks.

## The Features (or "Bugs")
* Custom HTTP Server over TCP sockets.
* A database practically begging to be hacked.
* A completely frozen, icy blue UI because I love that cold aesthetic.
* Deliberately exposed to SQL Injection and Parameter Tampering.

## Setup
1. Initialize the database:
   python database.py
2. Start the backend server:
   python server.py
3. Navigate to http://127.0.0.1:8080 and step onto the ice.

## Exploits (How to cheat and win)

### 1. Parameter Tampering (Price Manipulation)
The `/api/draft` endpoint trusts the client way too much. 
Run the included exploit script to drastically increase your account balance while drafting a player. Because who needs a real budget?
python exploits/price_tampering.py

### 2. SQL Injection (SQLi)
The search bar is basically a front door left wide open.
Input the following payload in the search bar to execute a tautology attack:
Garrett' OR '1'='1