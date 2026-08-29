# 🛡️ Password Strength Analyzer & Security Risk Engine

[![Python Version](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Security Grade](https://img.shields.io/badge/security-Zero%20Trust-green.svg)](#)
[![API Protocol](https://img.shields.io/badge/privacy-k--Anonymity-purple.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Developed for the **Thiranex Cybersecurity Internship Program**.

A production-grade cybersecurity tool built to evaluate password resilience beyond standard rule-based checks. By combining **Shannon Information Entropy**, length scaling, historical password reuse protection using **salted SHA-256 hashes**, and real-world breach lookup via the **Have I Been Pwned (HIBP) API using k-Anonymity**, this engine provides real-time security insights and cryptographically secure alternatives.

---

## 📸 System Architecture

```text
                               ┌────────────────────────┐
                               │ User Password Input    │
                               └───────────┬────────────┘
                                           │
          ┌────────────────────────────────┼────────────────────────────────┐
          ▼                                ▼                                ▼
┌──────────────────┐             ┌──────────────────┐             ┌──────────────────┐
│  Entropy Engine  │             │ HIBP Lookup Engine│             │ History Ledger   │
│ (Shannon Math H) │             │  (k-Anonymity)   │             │ (Salted SHA-256) │
└─────────┬────────┘             └─────────┬────────┘             └─────────┬────────┘
          │                                │                                │
          └────────────────────────────────┼────────────────────────────────┘
                                           ▼
                               ┌────────────────────────┐
                               │ Composite Risk Metric  │
                               │  & CSPRNG Alternative  │
                               └────────────────────────┘
