# Mitchell Brands apps

**Three shopping apps for a skincare group, live on the App Store and running on one Shopify back end.**

Each app connects the store to loyalty, email, SMS, push and an AI face scan, so a shopper moves from a skin concern to a repeat order without leaving the app.

**[Read the case study](https://www.wendelfreitas.com/mitchell-brands-apps/)** · **[Mitchell Brands](https://apps.apple.com/us/app/mitchell-brands/id6447674691)** · **[Fair & White](https://apps.apple.com/us/app/fair-white/id6478007405)** · **[Mitchell Beauty Hub](https://apps.apple.com/us/app/mitchell-beauty-hub/id6745685823)**

![Screens from the three apps](docs/cover.jpg)

## My role

I'm an e-commerce and growth marketer, not a developer. As Global E-Commerce and Growth Lead at Mitchell Group, I led the mobile app program from the business case to the App Store launches.

| | |
|---|---|
| **My role** | Program lead: business case, UX and information architecture, store integration, lifecycle and launch |
| **Platform** | Shopify with Shopney as the native app layer |
| **Connected systems** | Klaviyo, Smile.io rewards, SMS, push notifications and an AI face scan |
| **Status** | Three apps live on the App Store |

## The three apps

| | Mitchell Brands | Fair & White | Mitchell Beauty Hub |
|---|---|---|---|
| **Audience** | Shoppers across the group's brands | Fans of the flagship brand | Wholesale buyers |
| **On the App Store since** | April 2023 | February 2024 | May 2025 |
| **App Store rating** | 4.8 from 604 ratings | 4.7 from 1.1K ratings | New listing |
| **What stands out** | Shop by skin concern, best sellers, bundles | Sale countdowns, app-exclusive offers, 25 languages | Brand shortcuts, in-app messages, app-only deals |
| **Download** | [App Store](https://apps.apple.com/us/app/mitchell-brands/id6447674691) | [App Store](https://apps.apple.com/us/app/fair-white/id6478007405) | [App Store](https://apps.apple.com/us/app/mitchell-beauty-hub/id6745685823) |

### Mitchell Brands

| Home | Best sellers | Shop by concern | Category | Cart |
|---|---|---|---|---|
| ![](docs/screens/mb-02.jpg) | ![](docs/screens/mb-03.jpg) | ![](docs/screens/mb-04.jpg) | ![](docs/screens/mb-05.jpg) | ![](docs/screens/mb-06.jpg) |

### Fair & White

| Offers | Products | Product page | Menu | Checkout |
|---|---|---|---|---|
| ![](docs/screens/fw-07.jpg) | ![](docs/screens/fw-08.jpg) | ![](docs/screens/fw-09.jpg) | ![](docs/screens/fw-10.jpg) | ![](docs/screens/fw-11.jpg) |

### Mitchell Beauty Hub

| Home | Products | Product page | Menu | Checkout |
|---|---|---|---|---|
| ![](docs/screens/bh-12.jpg) | ![](docs/screens/bh-13.jpg) | ![](docs/screens/bh-14.jpg) | ![](docs/screens/bh-15.jpg) | ![](docs/screens/bh-16.jpg) |

## How it connects

```mermaid
flowchart LR
  scan[AI face scan] --> app[Shopney app]
  app <--> shopify[(Shopify)]
  shopify <--> klaviyo[Klaviyo]
  klaviyo --> msg[Email, SMS and push]
  shopify <--> smile[Smile.io rewards]
  smile --> app
```

| System | What it does in the apps |
|---|---|
| **Shopify** | The source of truth. Catalog, prices, inventory, customers and checkout live here, so the apps and the websites never disagree |
| **Shopney** | The native app layer on top of Shopify. A marketing team can design, launch and update three apps without a separate engineering roadmap |
| **Klaviyo** | Lifecycle messaging. App events feed the same profiles as the website, so welcome, replenishment and win-back flows know what a shopper did in the app |
| **Smile.io rewards** | Points, rewards and referrals. A shopper earns on every order and can see and redeem the balance inside the app |
| **SMS and push** | Direct channels for launches, restocks and sale countdowns, timed with email |
| **AI face scan** | A skin analysis step. The shopper scans their face, the app reads the main concerns and points to matching products through Shop by Concern |

## Decisions that shaped the program

| Decision | Why |
|---|---|
| **Shop by concern, not by brand** | Shoppers think in problems: dark spots, uneven tone, dry skin. The navigation starts there |
| **One back end** | Every app reads the same Shopify data. A price change or a new product is made once |
| **A reason to open the app** | App-exclusive offers, sale countdowns and a points balance give the app something the website does not have |
| **A different app for wholesale** | Wholesale buyers reorder, compare and message. They got their own storefront |

## About this repository

This is a case study, not the apps' source code. The apps belong to Mitchell Group USA LLC. Screenshots, ratings and dates come from the public App Store listings as of December 2026.

`site/case-page.html` is the case study published on wendelfreitas.com, in English, Spanish and Portuguese. `scripts/build_site.py` generates it.

---

**Wendel de Freitas** · E-commerce Director and growth marketer in Miami. 10+ years scaling DTC brands across the US, Europe, the Middle East and LATAM.

[Portfolio](https://www.wendelfreitas.com) · [All case studies](https://www.wendelfreitas.com/cases) · [LinkedIn](https://www.linkedin.com/in/wendel-de-freitas/)
