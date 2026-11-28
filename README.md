# GoodLife Gateway Fabric™ — SaaS & Autonomous Control Plane

[![Status](https://shields.io)](https://odynexaxis.biz)
[![NVIDIA Inception](https://shields.io)](https://odynexaxis.biz)
[![Next.js](https://shields.io)](https://nextjs.org)
[![TypeScript](https://shields.io)](https://typescriptlang.org)
[![Python](https://shields.io)](https://python.org)
[![PostgreSQL](https://shields.io)](https://postgresql.org)
[![Vercel](https://shields.io)](https://vercel.com)
[![Fly.io](https://shields.io)](https://fly.io)
[![Standard](https://shields.io™-0A2540?style=for-the-badge)](https://odynexaxis.biz)

**Odynex Axis Logistics LLC** · NVIDIA Inception · David Fabian Cadelinia · `david@odynexaxis.biz` · `229-364-1658` · [www.odynexaxis.biz](https://odynexaxis.biz)

---

## 1. Executive Architecture & Enterprise Stack

**GoodLife Gateway Fabric™** is a unified 50-year multi-agent architecture matrix and pre-fiduciary spatial coordination layer governed by the **Odynex Spatial Asset Standard (OSAS-1™)**. It pairs a Vercel-hosted Next.js SaaS product surface with an always-on Fly.io Python autonomous control plane backed by a single managed PostgreSQL source of truth.

| Layer | Technology / Protocol | Role & Operational Scope |
| :--- | :--- | :--- |
| **SaaS Edge Surface** | Next.js (App Router), TypeScript, Tailwind CSS | Customer portal, Learning Lab, RBAC dashboards, and API gateway (`/api/health`). |
| **Autonomous Control Plane** | Python 3.11+, FastAPI / Uvicorn, `autonomous_daemon.py` | 24/7 continuous orchestration, VBE safety gating, and JetWay simulation loops. |
| **Primary Data & State** | Managed PostgreSQL + Prisma ORM (`JSONB`) | Single source of truth for auth, RBAC entitlements, curriculum, and telemetry logs. |
| **Identity & Access** | NextAuth.js (Credentials + OAuth) | Role-based access control (`admin` / `investor` / `sponsor`) and session guards. |
| **Billing & Entitlements** | Stripe Checkout, Customer Portal & Webhooks | Automated subscription lifecycle management and entitlement provisioning. |
| **CI/CD & Observability** | GitHub Actions (`.github/workflows/ci.yml`), Vitest, Pytest | Automated build verification, unit testing, and continuous deployment. |

---

## 2. Implementation Status Matrix

| Area | Status |
| :--- | :--- |
| Marketing pages (Home, Platform, Solutions, Pricing, Learning Lab, About, Contact, Blog, FAQ, legal, Investors) | Implemented |
| Auth flows (Sign in, Sign up, Forgot password, Verify) | Implemented (Credentials; add OAuth as needed) |
| Dashboard tabs + RBAC guards (admin / investor / sponsor) | Implemented |
| Stripe Checkout + Customer Portal + Webhook entitlement updates | Implemented (requires Stripe env) |
| Email templates (welcome, trial, payment) | Scaffold (wire Resend) |
| Learning Lab seed curriculum | `prisma/seed.ts` |
| Unit tests for entitlements | `tests/unit` |
| CI workflow | `.github/workflows/ci.yml` |
| Health endpoint | `/api/health` |

---

## 3. Quick Start (Local Development)

```bash
npm install
cp .env.example .env.local
# Set DATABASE_URL, NEXTAUTH_SECRET, Stripe keys, Resend key
npx prisma db push
npm run db:seed
npm run dev
```

*(To run the Python control plane locally alongside the SaaS surface: `pip install -r requirements.txt && python autonomous_daemon.py`)*

---

## 4. Stripe Billing & Webhook Configuration

1. Create products and recurring prices in the **Stripe Dashboard**.
2. Set `STRIPE_PRICE_*` and `STRIPE_SECRET_KEY` environment variables.
3. Configure Webhook endpoint: `POST /api/stripe/webhook` listening for:
   * `checkout.session.completed`
   * `customer.subscription.*`
   * `invoice.payment_failed`
4. Enable the **Customer Portal** in Stripe Billing settings.

> **Note:** Payment processing is not live until Stripe API keys and price IDs are configured in your production environment.

---

## 5. Production Deployment

### SaaS Product Surface (Vercel — Recommended)

```bash
# Vercel + managed Postgres
vercel
# Set env vars, run migrations, configure Stripe webhook to production URL
```

### 24/7 Autonomous Control Plane (Fly.io)

The Fly.io Python control plane runs as a separate, always-on background service sharing `DATABASE_URL`:

```bash
fly secrets set DATABASE_URL="your_postgres_connection_string"
fly deploy --remote-only
```

---

## 6. Compliance, Regulatory & Legal Disclaimers

* **Pre-Launch Legal Review:** Youth/COPPA compliance, education data handling, securities/investor materials, sponsorship contracts, and marketing consent flows require professional legal review prior to commercial launch.
* **Pre-Fiduciary Technical Readiness Only:** All outputs, spatial models, and simulations under **OSAS-1™** and **CSAA™** provide pre-fiduciary technical readiness only and do not constitute licensed legal, tax, appraisal, investment, or land surveying advice.

---

## 7. Intellectual Property, Defensive Prior Art & International Protections

1. **Defensive Prior Art Publication (`35 U.S.C. § 102(a)(1)`):**  
   All public commit histories, architectural schemas, manifest files, and whitepapers committed to this repository constitute an irrevocable, cryptographically timestamped **Defensive Publication**, establishing constructive public notice and statutory priority of invention for **Odynex Axis Logistics LLC** and **David Fabian Cadelinia** globally.
2. **Statutory Trade Secret Protections (`DTSA` / `GTSA` / `TUTSA`):**  
   Private environment configurations, proprietary orchestration heuristics, and non-public model weights remain strictly protected trade secrets under the U.S. **Defend Trade Secrets Act (`18 U.S.C. § 1836`)**, the **Georgia Trade Secrets Act (`O.C.G.A. § 10-1-760`)**, and the **Texas Uniform Trade Secrets Act (`Tex. Civ. Prac. & Rem. Code Ch. 134A`)**.
3. **International Treaties (`WIPO` / `WTO TRIPS` / `Berne Convention`):**  
   Original source code, documentation, and architectural diagrams are protected across 181+ member states under the **Berne Convention for the Protection of Literary and Artistic Works**, the **WIPO Copyright Treaty (WCT)**, and the **WTO TRIPS Agreement** (*Article 10* — Computer Programs and Compilations of Data; *Article 39* — Protection of Undisclosed Information).
4. **Trademarks & Proprietary Marks:**  
   **GoodLife Gateway Fabric™**, **Odynex Axis Logistics™**, **OSAS-1™**, **CSAA™**, **Project Koridor™**, and **EarthTwin™** are trademarks and proprietary identifiers of **Odynex Axis Logistics LLC**.

---

**Odynex Axis Logistics LLC** · Albany, Georgia, USA · [www.odynexaxis.biz](https://odynexaxis.biz) · `david@odynexaxis.biz` · `(229) 364-1658`
