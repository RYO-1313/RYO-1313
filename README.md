<p align="center">
  <img src="assets/header.svg" alt="Case file: Youssef Touhami, aspiring L1 SOC analyst" width="100%">
</p>

## 🎫 Ticket summary

| Field | Value |
|---|---|
| **Analyst** | Youssef Touhami |
| **Status** | 🟡 Open: looking for an L1 SOC Analyst role |
| **Background** | IT and management student, teaching myself cybersecurity |
| **Evidence** | Phishing cases, lab attack simulations, YARA rules |

Hi, I'm Youssef 👋 I learn by opening a case, following the evidence and writing down why I reached my verdict. This page is my own ticket, so feel free to investigate me.

---

## 🧭 How I investigate

`Headers` → `Authentication` → `Links and payload` → `Reputation checks` → `Verdict`

I work from header to payload, document each red flag and justify the verdict. My usual tools are MXToolbox, VirusTotal, AbuseIPDB and Whois.

---

## 🎣 Your turn: spot the phish

>
> **From:** "Chronopost" `[sender redacted]`
> **Message:** Your parcel is waiting. Pay a €0.99 fee within 14 hours.
> **Button:** `[link removed]`

**Before you open the answer:** what would you check first?

<details>
<summary><b>🔍 Reveal my findings</b></summary>

<br>

**Verdict:** True Positive, Low Severity

| Evidence | Why it matters |
|---|---|
| All email authentication checks fail | The sender's identity is not backed up |
| Links go to a bulk tracking kit | Not where a real parcel notice should lead |
| 5 vendors flag the links | Independent reputation signal |
| €0.99 fee and 14-hour countdown | Small ask plus time pressure |

📂 [Read the full case](https://github.com/RYO-1313/Phishing-Investigation/tree/main/Fake-Chronopost-Delivery-2)

</details>

---

## 🗂️ Linked cases

| Case file | What is inside |
|---|---|
| [📧 Phishing investigations](https://github.com/RYO-1313/Phishing-Investigation) | 7 cases, including a [Netflix clone lure](https://github.com/RYO-1313/Phishing-Investigation/tree/main/Fake-Netflix-Account-Restriction) and a [toll payment scam](https://github.com/RYO-1313/Phishing-Investigation/tree/main/phishing-case-detran-toll) |
| [🪟 Event Viewer investigations](https://github.com/RYO-1313/Event-viewr-investigations) | RDP brute force followed by registry RunOnce persistence, mapped to MITRE ATT&CK |
| [📋 YARA rules](https://github.com/RYO-1313/Yara_rules) | Rules I write while learning malware detection, with notes |

---

## 🕒 Activity log

<!-- ACTIVITY:START -->
| Date | Case file | Entry |
|---|---|---|
| 2026-12-24 | Phishing-Investigation | [Add BEC   Malware atatched   quishing cases](https://github.com/RYO-1313/Phishing-Investigation/commit/b7f826e560b91b272510b542318f78c5cdd4622c) |
| 2026-12-22 | Event-viewr-investigations | [change narrative style](https://github.com/RYO-1313/Event-viewr-investigations/commit/66b34a8c1363289aaac29cd6d2a85dc13c499f0f) |
| 2026-12-18 | Event-viewr-investigations | [orgnizing the repo](https://github.com/RYO-1313/Event-viewr-investigations/commit/e5616fbd064b8f5c1a2ebb0ad9fb9cebac7c18d4) |
| 2026-12-18 | Event-viewr-investigations | [restructure and add a new case "ssh+schtask"](https://github.com/RYO-1313/Event-viewr-investigations/commit/63896dfe3c9c23c4d150fe38131d16f479045f71) |
| 2026-12-12 | Yara_rules | [wannacry update](https://github.com/RYO-1313/Yara_rules/commit/2e69e379c8901f41d1e2097b149ff5e994ec9696) |
<!-- ACTIVITY:END -->

---

## 🧰 Toolkit

| What I do | Tools | Evidence |
|---|---|---|
| Email header and reputation analysis | MXToolbox, VirusTotal, AbuseIPDB, Whois | [Phishing investigations](https://github.com/RYO-1313/Phishing-Investigation) |
| Windows log investigation and attack simulation | Event Viewer, Sysmon, Kali Linux, FlareVM | [Event Viewer investigations](https://github.com/RYO-1313/Event-viewr-investigations) |
| Writing malware detection rules | YARA, FlareVM | [YARA rules](https://github.com/RYO-1313/Yara_rules) |

**Also familiar with (practice, not yet written up):**
- **Malware triage:** DIE, PEStudio, FLOSS, Hybrid Analysis
- **SIEM:** Splunk basics (interface and simple queries, in TryHackMe rooms)
- **Offensive basics:** Nmap, Hydra, CTFs
- **Systems:** Linux (daily driver), Windows, Bash and PowerShell basics
- **Networking:** OSI model and common protocols

---

## 📚 In progress

| Learning | Progress (December 2026) |
|---|---|
| TryHackMe SOC Level 1 | 37% |
| TryHackMe Cyber Security 101 | 24% |
| TryHackMe SOC Level 2 | 6% |
| MITRE ATT&CK | Learning the basics |
| Computerized management diploma | 6 months remaining |

✅ **Completed:** TryHackMe Pre Security

<p><a href="https://tryhackme.com/p/RYO1313"><img src="assets/tryhackme.png" alt="My TryHackMe profile"></a></p>

---

## 📬 Escalate to me

[LinkedIn](https://www.linkedin.com/in/youssf-touhami/) · [TryHackMe](https://tryhackme.com/p/RYO1313) · [Root Me](https://www.root-me.org/RYO-1085006?lang=en)
