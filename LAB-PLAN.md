# Starter lab plan

Start after the oral on 11 Dec. About 1 hour per sitting. Each row = one write-up.
Check the "Free" tag on TryHackMe rooms; the free tier covers these as far as I know.

## Block 1: 12–23 Dec (winter break, 4–6 h/week)
| # | Lab | Platform | Track | Why |
|---|-----|----------|-------|-----|
| 1 | Intro to Defensive Security | TryHackMe | blue | What a SOC analyst does |
| 2 | Intro to Offensive Security | TryHackMe | red | How attackers think, in a safe lab |
| 3 | Advent of Cyber 2026 (pick 5–6 days) | TryHackMe, free | mixed | Free beginner tasks every December; rooms stay open after |
| 4 | Bandit levels 0–10 | OverTheWire | linux | Linux command line over SSH, no setup |

## Block 2: 27 Dec – 17 Jan
| # | Lab | Platform | Track | Why |
|---|-----|----------|-------|-----|
| 5 | Linux Fundamentals Parts 1–3 | TryHackMe | linux | Every SOC job ad asks for Linux |
| 6 | Networking Basics (course modules 1–4) | Cisco Skills for All | network | IP, ports, protocols |
| 7 | Bandit levels 11–20 | OverTheWire | linux | Pipes, permissions, networking tools |
| 8 | picoCTF practice: 3 "General Skills" problems | picoCTF | mixed | First CTF-style puzzles |

## Block 3: term (from 18 Jan, 2–3 h/week, one lab per week)
- Pre Security path (rest of it), then Cyber Security 101 if you buy Premium.
- Wireshark basics, then a log-analysis room (blue track).
- First project: `projects/log-analyser/` (Python).

## Workflow per lab (about 10 extra minutes)
1. Before: `bash scripts/new-lab.sh "TryHackMe" "Linux Fundamentals Part 1" linux`
2. During: keep the new README open and jot commands as you go.
3. After: fill "What I learned" and "How this shows up in a real job", set `status: "done"`.
4. Run `python3 scripts/update-index.py` (updates the table and labs.json for the website).
5. Commit and push: `git add . && git commit -m "Lab: Linux Fundamentals 1" && git push`

## Rules
- No flags, passwords or answers. No active CTFs or active Hack The Box machines. No graded HKR work.
