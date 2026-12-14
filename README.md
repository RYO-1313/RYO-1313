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

> **Reconstructed from the facts of my case, not the original wording.**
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
_The first automated update will appear here._
<!-- ACTIVITY:END -->

---

## 🧰 Toolkit

**SIEM / EDR:** Splunk, Wazuh · **Case management:** TheHive · **Simulation:** Kali Linux · **Malware analysis:** FlareVM · **Also:** Linux, Windows, networking, Python, Docker

## 📚 In progress

- TryHackMe SOC Level 2 path
- Splunk Education SOC Analyst course
- MITRE ATT&CK and NIST SP 800-61 basics
- Detection rule tuning in my lab
- YARA fundamentals

<p><a href="https://tryhackme.com/p/RYO1313"><img src="assets/tryhackme.png" alt="My TryHackMe profile"></a></p>

---

## 📬 Escalate to me

[LinkedIn](https://www.linkedin.com/in/youssf-touhami/) · [TryHackMe](https://tryhackme.com/p/RYO1313) · [Root Me](https://www.root-me.org/RYO-1085006?lang=en)
