#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lontong OSN Basi - OSINT AI CLI Tool
BY TRASER MRZONECIPHERGHOST77
"""

import os
import sys
import json
import time
import argparse
import requests
from datetime import datetime
from colorama import init, Fore, Style

init(autoreset=True)

# ============================================================
# BANNER ASCII
# ============================================================
BANNER = r"""
█▀▓ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄ ▄▀▀▀▀▀▄
▓ ▒ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▒ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓ ▓ ▄▀▀▀▄ ▓
▒ ░ ▒ ▒ ░ ▒ ▒ ▒ ░ ▒ ▒ ▒ ░▄░ ▒ ▒ ░ ▒ ▒ ▒ ░ ▒ ▒ ▒ ▀▀▀ ▒ ▒ ░ ▒ ▒ ▀▄ ▀▀▀ ▒ ▒ ░ ▒ ▒ █ ░ ▓
▒ ░ ░ ▓ ▒ ░ ▒ ▓ ░ ▓ ▒ ░ ░ ▓ ▒ ░ ▒ ▓ ░▀▀▀▓ ░ ▓ ▒ ░ ▀▄ ▀▀▀▄ ░ ▓ ▒ ░ █ ▓ ▓▀▓ █ █ ▓ ▓
█ █ ▓ ▓ █ █ ▓ ▓ █ ░ █ █ ▓ ▓ █ █ ▓ ▓ █ ▓ ▀▀▓ ▓ █ █ ▓ ▓ ▄▄▄▀▀▀▄ ▓ █ █ ▓ ▓ █ ▀▄▄▄▀ ░ █
▀▄▄▄▀ ░ █ █ ▒ ░ █ ▒ █ ▀▄▄▄▀ ░ █ █ ▒ ░ █ ▀▄▄▄▓ ░ █ ▀▄▄▄▀ ░ █ ▀▄▄▄▀ ░ █ █ ▒ ░ ▀▄▄▄▄▄▀
▀▄▄▄▄▄▀ ▒▄█ ░▀ █▄▓ ▀▄▄▄▄▄▀ ▒▄█ ░▀ ▀▄▄▄▄▄▄█ ▀▄▄▄▄▄▀ ▀▄▄▄▄▄▀ ▒▄█ ░▀
"""

SUBTITLE = "  [ LONTONG OSN BASI ]  BY TRASER MRZONECIPHERGHOST77  "

# ============================================================
# UTIL
# ============================================================
class C:
    R = Fore.RED
    G = Fore.GREEN
    Y = Fore.YELLOW
    B = Fore.BLUE
    M = Fore.MAGENTA
    CY = Fore.CYAN
    W = Fore.WHITE
    RS = Style.RESET_ALL
    DIM = Style.DIM

def log(msg, tag="INFO"):
    colors = {"INFO": C.CY, "OK": C.G, "WARN": C.Y, "ERR": C.R, "OSINT": C.M}
    c = colors.get(tag, C.W)
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"{C.DIM}[{ts}]{C.RS} {c}[{tag}]{C.RS} {msg}")

def banner():
    os.system("cls" if os.name == "nt" else "clear")
    print(C.CY + BANNER + C.RS)
    print(C.Y + SUBTITLE + C.RS)
    print(C.DIM + "=" * 90 + C.RS)
    print()

def menu():
    print(C.W + "  Menu:" + C.RS)
    opts = [
        ("1", "Username Lookup (multi-platform)"),
        ("2", "Domain / DNS Recon"),
        ("3", "Email Breach Check (HIBP)"),
        ("4", "IP Geolocation"),
        ("5", "GitHub User Recon"),
        ("6", "Subdomain Finder (crt.sh)"),
        ("7", "AI Analysis (rule-based summary)"),
        ("0", "Keluar"),
    ]
    for k, v in opts:
        print(f"   {C.G}[{k}]{C.RS} {v}")
    print()

# ============================================================
# MODUL OSINT
# ============================================================
HEADERS = {"User-Agent": "LontongOSN/1.0 (OSINT Educational)"}

def username_lookup(username):
    """Cek keberadaan username di beberapa platform publik."""
    log(f"Lookup username: {username}", "OSINT")
    platforms = {
        "GitHub":   f"https://github.com/{username}",
        "Twitter":  f"https://twitter.com/{username}",
        "Instagram":f"https://instagram.com/{username}",
        "Reddit":   f"https://reddit.com/user/{username}",
        "TikTok":   f"https://tiktok.com/@{username}",
        "Pinterest":f"https://pinterest.com/{username}",
        "Medium":   f"https://medium.com/@{username}",
        "Dev.to":   f"https://dev.to/{username}",
    }
    results = {}
    for name, url in platforms.items():
        try:
            r = requests.get(url, headers=HEADERS, timeout=8, allow_redirects=True)
            found = r.status_code == 200
            results[name] = {"url": url, "status": r.status_code, "found": found}
            sym = f"{C.G}✓ FOUND{C.RS}" if found else f"{C.R}✗ not found{C.RS}"
            print(f"   {C.CY}{name:<10}{C.RS} {sym}  {C.DIM}{url}{C.RS}")
        except Exception as e:
            results[name] = {"url": url, "error": str(e)}
            print(f"   {C.CY}{name:<10}{C.RS} {C.Y}! error{C.RS} {e}")
        time.sleep(0.3)
    return results

def domain_recon(domain):
    """DNS recon via Google DNS API (publik)."""
    log(f"DNS recon: {domain}", "OSINT")
    types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]
    out = {}
    for t in types:
        try:
            r = requests.get(
                f"https://dns.google/resolve?name={domain}&type={t}",
                headers=HEADERS, timeout=8
            )
            data = r.json()
            answers = data.get("Answer", [])
            out[t] = [a.get("data") for a in answers]
            if answers:
                print(f"   {C.CY}{t:<6}{C.RS} → " + ", ".join(out[t]))
            else:
                print(f"   {C.CY}{t:<6}{C.RS} {C.DIM}(kosong){C.RS}")
        except Exception as e:
            print(f"   {C.CY}{t:<6}{C.RS} {C.R}error: {e}{C.RS}")
    return out

def email_breach(email):
    """Cek breach pakai HIBP API (butuh API key)."""
    key = os.getenv("HIBP_API_KEY")
    if not key:
        log("HIBP_API_KEY belum di-set. Dapet gratis di https://haveibeenpwned.com/API/Key", "WARN")
        return None
    log(f"Cek breach: {email}", "OSINT")
    try:
        r = requests.get(
            f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}",
            headers={"hibp-api-key": key, "User-Agent": "LontongOSN"},
            timeout=10
        )
        if r.status_code == 200:
            breaches = r.json()
            print(f"   {C.R}⚠ {len(breaches)} breach ditemukan:{C.RS}")
            for b in breaches:
                print(f"     - {C.Y}{b['Name']}{C.RS} ({b.get('BreachDate','?')})")
            return breaches
        elif r.status_code == 404:
            print(f"   {C.G}✓ Tidak ada breach. Aman.{C.RS}")
            return []
        else:
            print(f"   {C.Y}Status {r.status_code}{C.RS}")
    except Exception as e:
        print(f"   {C.R}Error: {e}{C.RS}")
    return None

def ip_geo(ip):
    """IP geolocation pakai ip-api.com (free, non-commercial)."""
    log(f"IP geolocation: {ip}", "OSINT")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=8)
        d = r.json()
        if d.get("status") != "success":
            print(f"   {C.R}Gagal: {d.get('message')}{C.RS}")
            return None
        fields = ["country", "regionName", "city", "zip", "lat", "lon",
                  "isp", "org", "as", "timezone", "query"]
        for f in fields:
            if f in d:
                print(f"   {C.CY}{f:<10}{C.RS} : {d[f]}")
        return d
    except Exception as e:
        print(f"   {C.R}Error: {e}{C.RS}")
        return None

def github_recon(user):
    """GitHub public API - no auth needed buat basic."""
    log(f"GitHub recon: {user}", "OSINT")
    try:
        r = requests.get(f"https://api.github.com/users/{user}",
                         headers=HEADERS, timeout=8)
        if r.status_code != 200:
            print(f"   {C.R}User tidak ditemukan ({r.status_code}){C.RS}")
            return None
        u = r.json()
        keys = ["login","name","bio","company","location","blog","email",
                "public_repos","public_gists","followers","following","created_at","updated_at"]
        for k in keys:
            if u.get(k):
                print(f"   {C.CY}{k:<14}{C.RS} : {u[k]}")
        return u
    except Exception as e:
        print(f"   {C.R}Error: {e}{C.RS}")
        return None

def subdomain_crtsh(domain):
    """Subdomain finder via crt.sh (Certificate Transparency)."""
    log(f"Subdomain finder: {domain}", "OSINT")
    try:
        r = requests.get(
            f"https://crt.sh/?q=%25.{domain}&output=json",
            headers=HEADERS, timeout=20
        )
        data = r.json()
        subs = set()
        for entry in data:
            for name in entry.get("name_value", "").split("\n"):
                name = name.strip().lstrip("*.")
                if name:
                    subs.add(name)
        subs = sorted(subs)
        print(f"   {C.G}✓ {len(subs)} subdomain ditemukan:{C.RS}")
        for s in subs[:100]:
            print(f"     - {s}")
        if len(subs) > 100:
            print(f"   {C.DIM}... dan {len(subs)-100} lainnya{C.RS}")
        return subs
    except Exception as e:
        print(f"   {C.R}Error: {e}{C.RS}")
        return None

# ============================================================
# AI ANALYSIS (rule-based, no API key needed)
# ============================================================
def ai_analyze(data):
    """Analisis sederhana berbasis rule untuk semua hasil OSINT."""
    log("AI Analysis (rule-based)", "OSINT")
    if not data:
        print(f"   {C.Y}Belum ada data buat dianalisis.{C.RS}")
        return

    print(f"\n   {C.M}=== RINGKASAN AI ==={C.RS}")
    findings = []
    risks = []

    if "username" in data:
        found = [k for k, v in data["username"].items() if v.get("found")]
        if len(found) >= 3:
            risks.append(f"Username muncul di {len(found)} platform — jejak digital tinggi.")
        findings.append(f"Username ditemukan di: {', '.join(found) if found else 'tidak ada'}")

    if "domain" in data:
        d = data["domain"]
        if d.get("MX"):
            findings.append(f"Domain punya MX record ({len(d['MX'])} host) — aktif email.")
        if d.get("TXT"):
            spf = [t for t in d["TXT"] if "v=spf1" in str(t)]
            if not spf:
                risks.append("Tidak ada SPF record — rawan email spoofing.")

    if "ip" in data:
        i = data["ip"]
        findings.append(f"IP {i.get('query')} → {i.get('country')}, ISP {i.get('isp')}")
        if i.get("proxy"):
            risks.append("IP terdeteksi sebagai proxy/VPN.")

    if "github" in data:
        g = data["github"]
        findings.append(f"GitHub @{g['login']} — {g.get('public_repos',0)} repos, {g.get('followers',0)} followers")
        if g.get("email"):
            risks.append(f"Email publik terekspos di GitHub: {g['email']}")

    if "subdomains" in data and data["subdomains"]:
        findings.append(f"{len(data['subdomains'])} subdomain terekspos via crt.sh")
        admin = [s for s in data["subdomains"] if any(x in s for x in ["admin","dev","staging","test","internal"])]
        if admin:
            risks.append(f"Subdomain sensitif terdeteksi: {', '.join(admin[:5])}")

    print(f"   {C.G}Findings:{C.RS}")
    for f in findings:
        print(f"     • {f}")
    if risks:
        print(f"\n   {C.R}Risks / Perhatian:{C.RS}")
        for r in risks:
            print(f"     ⚠ {r}")
    else:
        print(f"\n   {C.G}Tidak ada risk signifikan terdeteksi.{C.RS}")

# ============================================================
# MAIN
# ============================================================
def interactive():
    banner()
    session_data = {}
    menu()
    while True:
        try:
            choice = input(C.G + "lontong> " + C.RS).strip()
        except (KeyboardInterrupt, EOFError):
            print("\n" + C.Y + "Bye 👋" + C.RS)
            break

        if choice in ("0", "exit", "quit"):
            print(C.Y + "Bye 👋" + C.RS)
            break
        elif choice == "1":
            u = input("   username> ").strip()
            session_data["username"] = username_lookup(u)
        elif choice == "2":
            d = input("   domain> ").strip()
            session_data["domain"] = domain_recon(d)
        elif choice == "3":
            e = input("   email> ").strip()
            session_data["email"] = email_breach(e)
        elif choice == "4":
            ip = input("   ip> ").strip()
            session_data["ip"] = ip_geo(ip)
        elif choice == "5":
            u = input("   github user> ").strip()
            session_data["github"] = github_recon(u)
        elif choice == "6":
            d = input("   domain> ").strip()
            session_data["subdomains"] = subdomain_crtsh(d)
        elif choice == "7":
            ai_analyze(session_data)
        else:
            print(C.R + "  Pilihan gak valid." + C.RS)
        print()

def cli():
    p = argparse.ArgumentParser(description="Lontong OSN Basi - OSINT CLI")
    p.add_argument("-u", "--username", help="Username lookup")
    p.add_argument("-d", "--domain", help="DNS recon")
    p.add_argument("-e", "--email", help="Email breach check")
    p.add_argument("-i", "--ip", help="IP geolocation")
    p.add_argument("-g", "--github", help="GitHub user recon")
    p.add_argument("-s", "--subdomain", help="Subdomain finder via crt.sh")
    p.add_argument("-a", "--analyze", action="store_true", help="AI analyze (interactive)")
    args = p.parse_args()

    banner()
    data = {}
    if args.username: data["username"] = username_lookup(args.username)
    if args.domain:   data["domain"] = domain_recon(args.domain)
    if args.email:    data["email"] = email_breach(args.email)
    if args.ip:       data["ip"] = ip_geo(args.ip)
    if args.github:   data["github"] = github_recon(args.github)
    if args.subdomain:data["subdomains"] = subdomain_crtsh(args.subdomain)
    if args.analyze or data:
        ai_analyze(data)

    if not any(vars(args).values()):
        interactive()

if __name__ == "__main__":
    cli()
