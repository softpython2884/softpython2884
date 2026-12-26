<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B0E14,100:1B2A4A&height=210&section=header&text=NightFury&fontColor=ffffff&fontSize=66&fontAlignY=34&desc=Full-Stack%20%C2%B7%20SysAdmin%20%C2%B7%20OS%20Builder&descSize=18&descAlignY=58&animation=fadeIn" width="100%" alt="NightFury" />

<a href="https://forgenet.fr">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=900&color=22D3EE&center=true&vCenter=true&width=800&lines=Founder+%40+Forge+Network+%E2%80%94+forgenet.fr;Multi-tenant+SaaS+%C2%B7+one+database+schema+per+customer;~20+apps+in+production+%C2%B7+445+models+%C2%B7+fr%2Fen%2Fes%2Fde;TypeScript+%C2%B7+Flutter+%C2%B7+Godot+%C2%B7+PostgreSQL+%C2%B7+Docker+%C2%B7+Debian" alt="What I do" />
</a>

<br/>

[![Forge Network](https://img.shields.io/badge/Forge_Network-forgenet.fr-7C3AED?style=flat-square&labelColor=0B0E14)](https://forgenet.fr)
[![Capibara](https://img.shields.io/badge/Capibara-capibara.fr-22D3EE?style=flat-square&labelColor=0B0E14&logo=icloud&logoColor=white)](https://capibara.fr)
[![Marcus](https://img.shields.io/badge/Marcus-marcusbot.fr-5865F2?style=flat-square&labelColor=0B0E14&logo=discord&logoColor=white)](https://marcusbot.fr)
[![Location](https://img.shields.io/badge/France-UTC%2B1-ffffff?style=flat-square&labelColor=0B0E14&logo=googlemaps&logoColor=22D3EE)](#)

</div>

---

### <img src="https://api.iconify.design/lucide/user-round.svg?color=%237C3AED&height=22" height="22" alt="" />&nbsp; About

I'm **NightFury**, a French developer, and I run **Forge Network** (`forgenet.fr`) — a non-profit
association that publishes the projects on this page.

I tend to take a product across its whole stack rather than one layer of it: the database and its
isolation model, the API, the interface, then the Debian machine it runs on — nginx, Docker, PM2,
certificates, backups. Most of what follows exists because something had to be decided at that
level.

```javascript
const nightFury = {
  role:    ["Full-Stack", "SysAdmin", "Data Eng", "OS Builder"],
  founder: "Forge Network · forgenet.fr",
  stack:   ["TypeScript", "Next.js", "React", "Node", "Dart", "Godot", "PostgreSQL", "Docker", "Linux"],
  now:     ["Capibara (SaaS suite)", "Knockisle (platform fighter)"],
  learning:"Scala & high-performance JVM systems",
};
```

---

## <img src="https://api.iconify.design/lucide/shield.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; OpenCoperLock &nbsp;·&nbsp; <sub>the open-source one</sub>

> My main open-source project. Most of the work below is private, so this is where the claims on
> this page can be checked against the source — along with Guildy, further down, whose code is
> public too.

<div align="center">

<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/hard-drive.svg?color=%237C3AED&height=24" height="24" alt="" /> A private cloud for one dedicated machine

*A self-hostable Drive — files, folders, quotas, sharing — with three things most "drop a file" tools don't have.*

![TypeScript](https://img.shields.io/badge/TypeScript-000?style=flat-square&labelColor=0B0E14&logo=typescript&logoColor=3178C6)
![Next.js](https://img.shields.io/badge/Next.js_15-000?style=flat-square&labelColor=0B0E14&logo=nextdotjs)
![Fastify](https://img.shields.io/badge/Fastify_5-000?style=flat-square&labelColor=0B0E14&logo=fastify)
![Prisma](https://img.shields.io/badge/Prisma_6-000?style=flat-square&labelColor=0B0E14&logo=prisma)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000?style=flat-square&labelColor=0B0E14&logo=postgresql&logoColor=4169E1)
![Docker](https://img.shields.io/badge/Docker-000?style=flat-square&labelColor=0B0E14&logo=docker&logoColor=2496ED)

**Quick-Upload** opens a temporary drop zone on any device from a code — no login — with optional
password, expiry and usage limit. **Remote-Upload** makes the server fetch a link itself, so a phone
on a metered connection never relays the bytes. **Hybrid encryption** is a choice made per folder:
encrypted at rest so the antivirus can still scan the file, or a zero-knowledge vault encrypted in
the browser that the server cannot read at all.

Shared Spaces are encrypted server-side only, because a zero-knowledge vault cannot be shared —
that trade-off is written in the docs rather than left for you to discover. Same for the rest:
background work runs inside the API process to keep a deployment to a single moving part, with
Redis/BullMQ documented as the upgrade for horizontal scale instead of required up front.

<sub>Antivirus scanning on upload · WebDAV mounting · personal-token REST API · desktop right-click integration · one-click self-update from GitHub · architecture, security policy and a candid threat model in `docs/`</sub>

![arch](https://img.shields.io/badge/Architecture-pnpm_monorepo-7C3AED?style=flat-square&labelColor=0B0E14)
![files](https://img.shields.io/badge/TS_files-~153-22D3EE?style=flat-square&labelColor=0B0E14)
![enc](https://img.shields.io/badge/At_rest-AES--256--GCM-7C3AED?style=flat-square&labelColor=0B0E14)
![hash](https://img.shields.io/badge/Passwords-Argon2id-22D3EE?style=flat-square&labelColor=0B0E14)
![license](https://img.shields.io/badge/License-AGPL_v3-7C3AED?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~134k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~10_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

[![Repo](https://img.shields.io/badge/▶_Read_the_source-181717?style=for-the-badge&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/OpenCoperLock)
[![Live](https://img.shields.io/badge/copper.forgenet.fr-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://copper.forgenet.fr)

</td></tr>
</table>

</div>

---

## <img src="https://api.iconify.design/lucide/rocket.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; Flagship Work

> Four systems in production, two games and a Minecraft mod. The mod's code is public; the other six
> are private — client work, products that are sold, and games whose source isn't ready to
> publish — so their links go to the live product or the download, and the numbers come from the
> repositories.

<div align="center">

<!-- ============== CAPIBARA ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/bird.svg?color=%237C3AED&height=24" height="24" alt="" /> Capibara &nbsp;·&nbsp; <sub>private · in production</sub>

*The software a small company runs its day on: quotes, invoices, accounting, customers, stock, staff, shop — and the website that fronts it.*

![Next.js](https://img.shields.io/badge/Next.js_15-000?style=flat-square&labelColor=0B0E14&logo=nextdotjs)
![React](https://img.shields.io/badge/React_19-000?style=flat-square&labelColor=0B0E14&logo=react&logoColor=61DAFB)
![tRPC](https://img.shields.io/badge/tRPC_v11-000?style=flat-square&labelColor=0B0E14&logo=trpc&logoColor=2596BE)
![Prisma](https://img.shields.io/badge/Prisma-000?style=flat-square&labelColor=0B0E14&logo=prisma)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000?style=flat-square&labelColor=0B0E14&logo=postgresql&logoColor=4169E1)
![Stripe](https://img.shields.io/badge/Stripe-000?style=flat-square&labelColor=0B0E14&logo=stripe&logoColor=635BFF)
![Docker](https://img.shields.io/badge/Docker-000?style=flat-square&labelColor=0B0E14&logo=docker&logoColor=2496ED)

Around twenty applications sharing one set of customers, one accounting ledger and one search index,
so an invoice, the stock movement behind it and the ticket about it are the same object seen from
three places. Each company also gets a public website it edits itself, built from blocks, served
from its own domain.

The isolation is structural rather than a filter: **every customer gets its own copy of the database
schema**, so one company's data can't turn up in another's query even if a `WHERE` clause is
forgotten. What it costs is honest to state — a schema change has to be replayed on every customer,
which is where the 332 tenant migrations come from, and why a deployment stops instead of running
new code against a database that hasn't caught up.

CRM · French invoicing (Factur-X) · Accounting with FEC export · Shop · Inventory · Manufacturing · Purchasing · Planning & bookings · E-signature · Support · Projects · HR · Training · Blog · Newsletter · Chat · Wiki & storage

<sub>Permissions are re-read from the database on every call rather than trusted from the session · Meilisearch, MinIO, a mail server with webmail, self-hosted video and a Stripe Connect marketplace each run as their own container · Not multi-region and not one database per client: a single Postgres holds them all, and scaling past one machine is a known open problem rather than a solved one.</sub>

![files](https://img.shields.io/badge/TS_files-~7%2C170-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~1.42M-22D3EE?style=flat-square&labelColor=0B0E14)
![models](https://img.shields.io/badge/Data_models-445-7C3AED?style=flat-square&labelColor=0B0E14)
![migrations](https://img.shields.io/badge/Tenant_migrations-332-22D3EE?style=flat-square&labelColor=0B0E14)
![tests](https://img.shields.io/badge/Tests-31%2C500%2B-7C3AED?style=flat-square&labelColor=0B0E14)
![langs](https://img.shields.io/badge/Locales-fr_en_es_de-22D3EE?style=flat-square&labelColor=0B0E14)
![svc](https://img.shields.io/badge/Docker_services-23-7C3AED?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~7.03M%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~541_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>Payment, security and compliance code is 14 % of the lines and 32 % of that estimate.</i></sub>

[![Visit Capibara](https://img.shields.io/badge/▶_capibara.fr-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://capibara.fr)
[![Forge Network](https://img.shields.io/badge/forgenet.fr-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://forgenet.fr)

</td></tr>
</table>

<!-- ============== FORGE NETWORK ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/layout-dashboard.svg?color=%237C3AED&height=24" height="24" alt="" /> Forge Network &nbsp;·&nbsp; <sub>forgenet.fr</sub>

*The group's own site, rebuilt this year: its products, a store with licences and downloads, server hosting and certifications.*

![React](https://img.shields.io/badge/React_19-000?style=flat-square&labelColor=0B0E14&logo=react&logoColor=61DAFB)
![React Router](https://img.shields.io/badge/React_Router_7-000?style=flat-square&labelColor=0B0E14&logo=reactrouter&logoColor=CA4245)
![Vite](https://img.shields.io/badge/Vite_6-000?style=flat-square&labelColor=0B0E14&logo=vite&logoColor=646CFF)
![Express](https://img.shields.io/badge/Express_4-000?style=flat-square&labelColor=0B0E14&logo=express)
![Prisma](https://img.shields.io/badge/Prisma_6-000?style=flat-square&labelColor=0B0E14&logo=prisma)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000?style=flat-square&labelColor=0B0E14&logo=postgresql&logoColor=4169E1)
![Stripe](https://img.shields.io/badge/Stripe-000?style=flat-square&labelColor=0B0E14&logo=stripe&logoColor=635BFF)

**The Cloud** rents out servers with a console, a web file manager and backups in the browser. A
Cloud Box behaves like a small VPS — root over SSH, your own packages, everything kept across
restarts — but it isn't a virtual machine: the sandbox refuses the privileges a normal SSH daemon
needs, so the whole system lives in the one writable volume, runs under proot and brings its own
SSH server. The one thing it can't do is run Docker.

**Forge Licensing** issues the licence keys for the group's software. Every answer is signed, so an
application can verify a licence without calling home and a captured answer can't be replayed as a
valid one. Elipse RSAI runs on it.

<sub>Pages rendered on the server, ~122 KB of gzipped JavaScript on the home page · store with Stripe checkout and automatic licence delivery · downloads that open only to an active licence · OpenCoperLock deploys from its own page, and every server gets an HTTPS address · certification program (27 tracks × 4 levels × 5 real-project briefs) · news feed with RSS</sub>

![models](https://img.shields.io/badge/Data_models-96-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~42k-22D3EE?style=flat-square&labelColor=0B0E14)
![routes](https://img.shields.io/badge/API_route_files-27-7C3AED?style=flat-square&labelColor=0B0E14)
![cert](https://img.shields.io/badge/Assessments-540-22D3EE?style=flat-square&labelColor=0B0E14)
![sig](https://img.shields.io/badge/Licences-signed_%C2%B7_offline--verifiable-7C3AED?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~597k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~46_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>The highest written/kept ratio on this page, 2.59×: the redesign removed more code than it added.</i></sub>

[![Live](https://img.shields.io/badge/▶_forgenet.fr-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://forgenet.fr)
[![Console](https://img.shields.io/badge/console.forgenet.fr-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://console.forgenet.fr)

</td></tr>
</table>

<!-- ============== MARCUS ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/bot.svg?color=%237C3AED&height=24" height="24" alt="" /> Marcus &nbsp;·&nbsp; <sub>marcusbot.fr</sub>

<sub><img src="https://api.iconify.design/lucide/circle-pause.svg?color=%2394A3B8&height=12" height="12" alt="" /> Maintenance on hold while I finish Capibara; it picks up again right after.</sub>

*A Discord bot that server owners extend themselves — by drawing what they want, not by writing code.*

![Discord.js](https://img.shields.io/badge/Discord.js_14-000?style=flat-square&labelColor=0B0E14&logo=discord&logoColor=5865F2)
![Next.js](https://img.shields.io/badge/Next.js_15-000?style=flat-square&labelColor=0B0E14&logo=nextdotjs)
![SQLite](https://img.shields.io/badge/better--sqlite3-000?style=flat-square&labelColor=0B0E14&logo=sqlite&logoColor=003B57)
![Gemini](https://img.shields.io/badge/Genkit_·_Gemini_2.5-000?style=flat-square&labelColor=0B0E14&logo=googlegemini&logoColor=8E75FF)

The usual bot features — 97 commands, levels, moderation with an AI pass, premium tiers — plus a
visual editor where a module is a diagram of blocks. Nothing is compiled: the editor saves a graph
and one interpreter walks it at runtime, so a server owner can build a ticket system or a role menu
without touching a line of TypeScript.

The hard part was never the editor. A button posted in a Discord channel outlives the process that
posted it, so every component is written to the database and restored when the bot boots — without
that, each restart leaves dead buttons in old messages. That, and the fact that Discord's limits
(five buttons a row, five rows a message) have to be enforced in the editor rather than discovered
by the user when the message fails to send.

![files](https://img.shields.io/badge/Files-~620-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~114k-22D3EE?style=flat-square&labelColor=0B0E14)
![cmd](https://img.shields.io/badge/Commands-97-7C3AED?style=flat-square&labelColor=0B0E14)
![events](https://img.shields.io/badge/Event_handlers-117-22D3EE?style=flat-square&labelColor=0B0E14)
![flows](https://img.shields.io/badge/AI_flows-31-7C3AED?style=flat-square&labelColor=0B0E14)
![rework](https://img.shields.io/badge/Written_%2F_kept-2.02x-22D3EE?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~787k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~61_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>Not a flattering number, and it stays: 2.02× more lines were written than survive. The visual editor was rebuilt more than once.</i></sub>

[![Live](https://img.shields.io/badge/▶_marcusbot.fr-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://marcusbot.fr)

</td></tr>
</table>

<!-- ============== ELIPSE RSAI ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/heart-pulse.svg?color=%237C3AED&height=24" height="24" alt="" /> Elipse RSAI &nbsp;·&nbsp; <sub>private · shipped</sub>

*A field app for the health referents who follow French nurseries — on the phone, in the car, with no signal and no account.*

![Flutter](https://img.shields.io/badge/Flutter_3-000?style=flat-square&labelColor=0B0E14&logo=flutter&logoColor=02569B)
![Dart](https://img.shields.io/badge/Dart_3-000?style=flat-square&labelColor=0B0E14&logo=dart&logoColor=0175C2)
![SQLite](https://img.shields.io/badge/SQLite-000?style=flat-square&labelColor=0B0E14&logo=sqlite&logoColor=003B57)
![Android](https://img.shields.io/badge/Android_8%2B-000?style=flat-square&labelColor=0B0E14&logo=android&logoColor=3DDC84)
![Windows](https://img.shields.io/badge/Windows_10%2B-000?style=flat-square&labelColor=0B0E14&logo=windows&logoColor=0078D4)

A referent covers 5 to 30 nurseries and owes each one a number of hours set by decree, split by
quarter, and has to be able to prove it. Between two visits it gets written on a notepad, or not at
all, and reconstructed in December. The app logs a visit in three taps, keeps four counters per
nursery, and flags the quarter that is drifting — the quarterly minimum is the one people miss, you
can reach the annual total and still be short on three quarters. It then writes the paperwork —
visit reports, referral letters, care plans, annual review — as PDFs, offline.

Nothing leaves the device, and that is a consequence rather than a preference. Records naming a
child are health data; hosting them in France requires a certification well out of reach for a
project this size, so the hosted version was dropped and the server removed entirely. The bill lands
on synchronisation: with no server to reconcile against, two devices sync directly over the local
wifi, or through an encrypted file on a USB stick when the nursery network keeps them apart — which
it often does.

<sub>Local database with sensitive fields encrypted · devices paired by QR code and a six-digit code read out loud · PDF engine written in Dart, no network · the only outbound call checks the licence and carries no data about anyone · an expired licence drops the app to read-only and never holds the records hostage</sub>

![files](https://img.shields.io/badge/Dart_files-227-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~107k-22D3EE?style=flat-square&labelColor=0B0E14)
![screens](https://img.shields.io/badge/Screens-53-7C3AED?style=flat-square&labelColor=0B0E14)
![tests](https://img.shields.io/badge/Test_files-94-22D3EE?style=flat-square&labelColor=0B0E14)
![targets](https://img.shields.io/badge/Targets-Android_%26_Windows-7C3AED?style=flat-square&labelColor=0B0E14)
![version](https://img.shields.io/badge/Version-1.10.0-22D3EE?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~469k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~36_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>37k lines of tests against 70k lines of app. The rules that decide whether someone is compliant are kept apart from the interface so they can be tested on their own.</i></sub>

[![Download](https://img.shields.io/badge/▶_Download-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://forgenet.fr/telechargements/elipse)

</td></tr>
</table>

<!-- ============== FALLENDED ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/castle.svg?color=%237C3AED&height=24" height="24" alt="" /> Fallended &nbsp;·&nbsp; <sub>private · playable build</sub>

*A voxel arena for four kingdoms: five minutes to dig in, then an hour to break the other three hearts before they break yours.*

![Godot](https://img.shields.io/badge/Godot_4.7-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)
![GDScript](https://img.shields.io/badge/GDScript-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)
![ENet](https://img.shields.io/badge/ENet_multiplayer-000?style=flat-square&labelColor=0B0E14)
![Windows](https://img.shields.io/badge/Windows-000?style=flat-square&labelColor=0B0E14)

Each kingdom has a heart crystal, a base, and a shaft down into caves full of ore and creatures. For
the first five minutes no player can touch you: you mine, you fortify, you go down. Then it all
opens — walls come down, charges go against hearts, a boss wakes at minute 35 and sides with nobody,
a storm takes the light for the last ten minutes, and sudden death settles what's left. The map is
generated for every match; one player hosts and the others type in the address.

The choice everything else follows from: **solo is the server**. Godot runs a single-player game as
a server without a line of networking code, so there was never an "add multiplayer later" step —
every rule was written once, on the server, from the start. The price is where the bugs hide. In
solo the server *is* the player, so anything decided on the wrong side of the network passes every
test: a client took fall damage on a hay bale the host landed on safely, and the death screen came
up twice, but only on the machine that wasn't hosting. The checks that count now load the real
game, and one of them starts a second copy and connects the two.

<sub>70-minute matches, 2 to 16 players · each machine owns its player's position and the server clamps what it claims · other players are drawn about a tenth of a second behind, a delay sized from the connection's own jitter, so they don't stutter on a poor line · a custom skin crosses the network once, keyed on its content, so nobody downloads a picture they already have · Minecraft resource packs drop in · controller support</sub>

![files](https://img.shields.io/badge/GDScript_files-379-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~307k-22D3EE?style=flat-square&labelColor=0B0E14)
![gates](https://img.shields.io/badge/Test_gates-77-7C3AED?style=flat-square&labelColor=0B0E14)
![blocks](https://img.shields.io/badge/Block_types-102-22D3EE?style=flat-square&labelColor=0B0E14)
![species](https://img.shields.io/badge/Creature_species-11-7C3AED?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~982k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~76_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>More code checks the game than is the game: 161k lines of tests, labs and benchmarks against 141k lines of game.</i></sub>

[![Play](https://img.shields.io/badge/▶_fallended.forgenet.fr-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://fallended.forgenet.fr)
[![Download](https://img.shields.io/badge/Download_%C2%B7_Windows-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://fallended.forgenet.fr/#dl)

</td></tr>
</table>

<!-- ============== KNOCKISLE ============== -->
<table>
<tr><td width="850" align="center">

### <img src="assets/icons/swords.svg" height="24" alt="" /> Knockisle &nbsp;·&nbsp; <sub>private · free download</sub>

*A platform fighter on floating islands: the more you get hit, the further you fly. One to four players, on one screen or online.*

![Godot](https://img.shields.io/badge/Godot_4.8-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)
![GDScript](https://img.shields.io/badge/GDScript-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)
![netfox](https://img.shields.io/badge/netfox_·_noray-000?style=flat-square&labelColor=0B0E14)
![Windows](https://img.shields.io/badge/Windows-000?style=flat-square&labelColor=0B0E14)

There is no health bar to drain. Every hit raises a percentage, and the higher it climbs the further
the next one throws you; leave the screen and you lose a life. Twelve fighters, each with their own
weapons and ultimate, on five islands that join in: windmill sails you can stand on, a beam that cuts
across the bridge, lava bombs, platforms hung from a flying ship. One player hosts and sends a code,
no account needed, and bots fill the empty seats.

The choice everything else follows from: **a match contains no decimals**. Online, each machine plays
ahead on a guess of what the others are pressing, then rewinds and replays when the guess was wrong.
That only works if every machine reaches exactly the same result, so the whole match is one array of
integers, Godot's own physics is left out of the fight, and a test fails if a floating-point number
turns up in the match code. What it buys is a thin connection: mostly the buttons pressed, plus a full
copy of the match ten times a second to catch any drift.

<sub>Tournaments from 4 to 16 players, where each online duel is refereed by one of its two players rather than by the host · ten seconds to come back after a dropped connection · eight-lesson tutorial and a training mode that shows what each hit reaches · 60 fps on a laptop without a dedicated graphics card · French and English, remappable keys, large text, colour-blind colours · if the host leaves, the match ends · pictures, voices and music are AI-generated</sub>

![files](https://img.shields.io/badge/GDScript_files-63-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~18k-22D3EE?style=flat-square&labelColor=0B0E14)
![fighters](https://img.shields.io/badge/Fighters-12-7C3AED?style=flat-square&labelColor=0B0E14)
![arenas](https://img.shields.io/badge/Arenas-5-22D3EE?style=flat-square&labelColor=0B0E14)
![checks](https://img.shields.io/badge/Simulation_checks-235-7C3AED?style=flat-square&labelColor=0B0E14)
![version](https://img.shields.io/badge/Version-0.9.1-22D3EE?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~121k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~9_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>First playable on 22 December 2026, version 0.9.1 four days later. The count leaves out the networking add-ons, which I didn't write.</i></sub>

[![Play](https://img.shields.io/badge/▶_knockisle.forgenet.fr-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://knockisle.forgenet.fr)
[![Download](https://img.shields.io/badge/Download_%C2%B7_Windows-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://forgenet.fr/telechargements/knockisle)

</td></tr>
</table>

<!-- ============== GUILDY ============== -->
<table>
<tr><td width="850" align="center">

### <img src="https://api.iconify.design/lucide/flag.svg?color=%237C3AED&height=24" height="24" alt="" /> Guildy &nbsp;·&nbsp; <sub>source available · server-side mod</sub>

*Cooperative survival for Minecraft guilds: plant a flag, hold the base through the night, and put the villagers to work.*

![Java](https://img.shields.io/badge/Java_25-000?style=flat-square&labelColor=0B0E14&logo=openjdk&logoColor=white)
![Fabric](https://img.shields.io/badge/Fabric_·_Minecraft_26.3-000?style=flat-square&labelColor=0B0E14)
![Gradle](https://img.shields.io/badge/Gradle-000?style=flat-square&labelColor=0B0E14&logo=gradle&logoColor=white)
![JUnit](https://img.shields.io/badge/JUnit_5-000?style=flat-square&labelColor=0B0E14&logo=junit5&logoColor=25A162)

A guild founds its base with a flag, the heart it has to defend, and grows its land chunk by chunk
with more flags. Every night a horde comes for that heart, drawn from seven themes and a little
harder each time, with elites and a boss under its own bar; some nights are blood nights. In
between, the villagers work: they sort the chests, dig a real mine down a spiral staircase, and
raise a `.schem` or `.litematic` from the guild's storage, crafting, smelting or harvesting
whatever is missing.

The choice everything else follows from: **nothing to install on the player's side**. The mod runs
on the server alone, so players join with the unmodded game, and every screen is built from what
vanilla Minecraft can already show: chest menus, titles, the action bar, boss bars, clickable chat.
The one thing that can't be done that way is a new look — the unique weapons only get their own
textures through an optional resource pack, and they play the same without it.

<sub>Guild levels up to 100 · 8 ruins in the Overworld and the Nether, each with a boss that comes back harder · unique weapons with serial numbers, never dealt twice to the same guild · 19 single-use spell scrolls · every setting in commented JSON5, reloaded without a restart · LuckPerms permissions</sub>

![files](https://img.shields.io/badge/Java_files-852-7C3AED?style=flat-square&labelColor=0B0E14)
![loc](https://img.shields.io/badge/LOC-~183k-22D3EE?style=flat-square&labelColor=0B0E14)
![tests](https://img.shields.io/badge/Tests-1%2C197-7C3AED?style=flat-square&labelColor=0B0E14)
![quests](https://img.shields.io/badge/Quest_types-17-22D3EE?style=flat-square&labelColor=0B0E14)
![unique](https://img.shields.io/badge/Unique_items-33-7C3AED?style=flat-square&labelColor=0B0E14)
![version](https://img.shields.io/badge/Version-1.17.0-22D3EE?style=flat-square&labelColor=0B0E14)

<br/>

![cost](https://img.shields.io/badge/Est._rebuild_cost-~927k%E2%82%AC-F59E0B?style=flat-square&labelColor=0B0E14)
![effort](https://img.shields.io/badge/Est._effort-~71_person--months-F59E0B?style=flat-square&labelColor=0B0E14)

<sub><i>259 of the 1,197 tests are GameTests: they boot a real Minecraft server and check the mod inside a test world.</i></sub>

[![Code](https://img.shields.io/badge/▶_Source_code-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://github.com/softpython2884/Guildy)
[![Download](https://img.shields.io/badge/Download_%C2%B7_latest_release-22D3EE?style=for-the-badge&labelColor=0B0E14)](https://github.com/softpython2884/Guildy/releases/latest)

</td></tr>
</table>

<br/>

### <img src="https://api.iconify.design/lucide/calculator.svg?color=%237C3AED&height=24" height="24" alt="" />&nbsp; Where those estimates come from

| Project | Lines counted | Effort | Rebuild cost | Written / kept |
|:---|---:|---:|---:|---:|
| **Capibara** | 1 552 946 | 541 person-months | ~7.03 M€ | 1.17× |
| **Fallended** | 357 433 | 76 person-months | ~982 k€ | n/a |
| **Guildy** | 214 208 | 71 person-months | ~927 k€ | 1.10× |
| **Marcus** | 125 788 | 61 person-months | ~787 k€ | 2.02× |
| **Forge Network** | 70 128 | 46 person-months | ~597 k€ | 2.59× |
| **Elipse RSAI** | 118 299 | 36 person-months | ~469 k€ | 1.09× |
| **OpenCoperLock** | 29 105 | 10 person-months | ~134 k€ | 1.12× |
| **Knockisle** | 29 508 | 9 person-months | ~121 k€ | 1.10× |

<sub><b>Not money anyone spent.</b> <i>These estimate what it would cost to <b>rebuild</b> each project from scratch with a senior team at the 2026 French senior rate (~650 €/day) — and they are computed rather than guessed. The script is <a href="tools/estimate.py"><code>tools/estimate.py</code></a> and it runs on any of these repositories.</i></sub>

<sub><b>How.</b> <i>Every file is sorted into a zone — payment, security, compliance, integrations, business logic, interface, data model, infrastructure, tests, docs — and each zone carries its own lines-per-hour rate, because billing code with idempotency, webhooks and reconciliation does not cost what CRUD costs. Blank lines cost nothing, and a comment is billed at the documentation rate rather than at the rate of the code it explains. A game is sorted with its own table, one for Godot and one for Minecraft mods: it has no billing or compliance code, and those keywords would only misfile it — "verify" would put 77 test gates under security, and "merchant" a travelling trader under billing. Git history then adds what was written and later rewritten or thrown away, since abandoned work took the same time, and an overhead factor covers what leaves no file behind: architecture, deployment, operations.</i></sub>

<sub><b>A person-month</b> <i>is one person working full time for one month. It is a unit of effort, not a headcount — 541 person-months is roughly what a team of ~135 delivers in four months.</i></sub>

<sub><b>Three caveats.</b> <i>The productivity assumption sits at the optimistic end of the published 10–20 lines/hour range, so if these figures are wrong they are low rather than high. On Capibara, payment, security and compliance code is 14 % of the lines but 32 % of the estimate — which is exactly why a flat average would have been worthless here. And Fallended's git history starts with a backup of the whole project on 17 September 2026, so its written/kept ratio can't be measured and its estimate carries almost no rework — one more reason it errs low.</i></sub>

</div>

---

## <img src="https://api.iconify.design/lucide/package-open.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; More public repositories

> Experiments, tools and weekend builds. Smaller, and that's the point.

<div align="center">

<table>
<tr>
<td width="425" valign="top">

#### <img src="https://api.iconify.design/lucide/brain.svg?color=%237C3AED&height=20" height="20" alt="" /> [Gemini-Assistant](https://github.com/softpython2884/Gemini-Assistant)

A clipboard assistant that stays in the background. A hotkey grabs the selection from whatever
application is in front, sends it to Gemini and pastes the answer at the cursor — falling back to
another model when a quota runs out.

![Python](https://img.shields.io/badge/Python-000?style=flat-square&labelColor=0B0E14&logo=python&logoColor=3776AB)
![Gemini](https://img.shields.io/badge/Google_Gemini-000?style=flat-square&labelColor=0B0E14&logo=googlegemini&logoColor=8E75FF)

[![Repo](https://img.shields.io/badge/Code-181717?style=flat-square&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/Gemini-Assistant)

</td>
<td width="425" valign="top">

#### <img src="https://api.iconify.design/lucide/link.svg?color=%237C3AED&height=20" height="20" alt="" /> [NightSlavery](https://github.com/softpython2884/NightSlavery)

A Minecraft Fabric mod (1.21, Java 21) inspired by *Kenshi*: capture built as a state machine —
free, knocked out, imprisoned, enslaved — with cages, a control scepter, escapes, rebellions, and
gamerule switches so it can't be used to grief a server.

![Java](https://img.shields.io/badge/Java_21-000?style=flat-square&labelColor=0B0E14&logo=openjdk&logoColor=white)
![Fabric](https://img.shields.io/badge/Fabric_·_MC_1.21-000?style=flat-square&labelColor=0B0E14)

[![Repo](https://img.shields.io/badge/Code-181717?style=flat-square&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/NightSlavery)

</td>
</tr>
<tr>
<td width="425" valign="top">

#### <img src="assets/icons/aperture.svg" height="20" alt="" /> [SinkLink](https://github.com/softpython2884/SinkLink)

A photo editor that runs entirely in the browser: the ease of Snapseed with the precision of a raw
developer. Point, brush and gradient local edits, curves, HDR, depth of field — rendered with WebGL 2
shaders, no framework, and the photo never leaves the machine.

![JavaScript](https://img.shields.io/badge/JavaScript-000?style=flat-square&labelColor=0B0E14&logo=javascript&logoColor=F7DF1E)
![WebGL](https://img.shields.io/badge/WebGL_2-000?style=flat-square&labelColor=0B0E14&logo=webgl&logoColor=white)

[![Repo](https://img.shields.io/badge/Code-181717?style=flat-square&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/SinkLink)

</td>
<td width="425" valign="top">

#### <img src="https://api.iconify.design/lucide/sliders-horizontal.svg?color=%237C3AED&height=20" height="20" alt="" /> StreamDeck utilities

Gaming and office setups need different mice and different speakers. Two PowerShell scripts on one
key: **MouseMode** swaps the Windows pointer profile, **AudioSwitcher** changes the default output
*and* moves every running application onto the new device.

![PowerShell](https://img.shields.io/badge/PowerShell-000?style=flat-square&labelColor=0B0E14&logo=powershell&logoColor=5391FE)

[![MouseMode](https://img.shields.io/badge/MouseMode-181717?style=flat-square&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/MouseMode)
[![AudioSwitcher](https://img.shields.io/badge/AudioSwitcher-181717?style=flat-square&labelColor=0B0E14&logo=github)](https://github.com/softpython2884/AudioSwitcher)

</td>
</tr>
</table>

<sub><b>Also in the lab</b></sub>

[![Macro](https://img.shields.io/badge/Macro-controller--driven_TV_launcher-7C3AED?style=flat-square&labelColor=0B0E14)](https://github.com/softpython2884/Macro)
[![Mp3Utils](https://img.shields.io/badge/Mp3Utils-DJ_playlists_to_tagged_MP3-22D3EE?style=flat-square&labelColor=0B0E14)](https://github.com/softpython2884/Mp3Utils)
[![CreepOS](https://img.shields.io/badge/CreepOS-horror_fake--OS_game-7C3AED?style=flat-square&labelColor=0B0E14)](https://github.com/softpython2884/CreepOS)

</div>

---

## <img src="https://api.iconify.design/lucide/wrench.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; Tech Stack

<div align="center">

**Languages**

![TypeScript](https://img.shields.io/badge/TypeScript-000?style=flat-square&labelColor=0B0E14&logo=typescript&logoColor=3178C6)
![JavaScript](https://img.shields.io/badge/JavaScript-000?style=flat-square&labelColor=0B0E14&logo=javascript&logoColor=F7DF1E)
![Python](https://img.shields.io/badge/Python-000?style=flat-square&labelColor=0B0E14&logo=python&logoColor=3776AB)
![Dart](https://img.shields.io/badge/Dart-000?style=flat-square&labelColor=0B0E14&logo=dart&logoColor=0175C2)
![GDScript](https://img.shields.io/badge/GDScript-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)
![Java](https://img.shields.io/badge/Java-000?style=flat-square&labelColor=0B0E14&logo=openjdk&logoColor=white)
![Scala](https://img.shields.io/badge/Scala-000?style=flat-square&labelColor=0B0E14&logo=scala&logoColor=DC322F)
![C++](https://img.shields.io/badge/C++-000?style=flat-square&labelColor=0B0E14&logo=cplusplus&logoColor=00599C)
![Bash](https://img.shields.io/badge/Bash-000?style=flat-square&labelColor=0B0E14&logo=gnubash&logoColor=4EAA25)

**Frontend & clients**

![Next.js](https://img.shields.io/badge/Next.js-000?style=flat-square&labelColor=0B0E14&logo=nextdotjs)
![React](https://img.shields.io/badge/React-000?style=flat-square&labelColor=0B0E14&logo=react&logoColor=61DAFB)
![Tailwind](https://img.shields.io/badge/Tailwind-000?style=flat-square&labelColor=0B0E14&logo=tailwindcss&logoColor=38BDF8)
![Vite](https://img.shields.io/badge/Vite-000?style=flat-square&labelColor=0B0E14&logo=vite&logoColor=646CFF)
![Flutter](https://img.shields.io/badge/Flutter-000?style=flat-square&labelColor=0B0E14&logo=flutter&logoColor=02569B)
![Godot](https://img.shields.io/badge/Godot-000?style=flat-square&labelColor=0B0E14&logo=godotengine&logoColor=478CBF)

**Backend & Data**

![Node.js](https://img.shields.io/badge/Node.js-000?style=flat-square&labelColor=0B0E14&logo=nodedotjs&logoColor=339933)
![tRPC](https://img.shields.io/badge/tRPC-000?style=flat-square&labelColor=0B0E14&logo=trpc&logoColor=2596BE)
![Express](https://img.shields.io/badge/Express-000?style=flat-square&labelColor=0B0E14&logo=express)
![Prisma](https://img.shields.io/badge/Prisma-000?style=flat-square&labelColor=0B0E14&logo=prisma)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000?style=flat-square&labelColor=0B0E14&logo=postgresql&logoColor=4169E1)
![Redis](https://img.shields.io/badge/Redis-000?style=flat-square&labelColor=0B0E14&logo=redis&logoColor=DC382D)
![MongoDB](https://img.shields.io/badge/MongoDB-000?style=flat-square&labelColor=0B0E14&logo=mongodb&logoColor=47A248)

**Systems & DevOps**

![Linux](https://img.shields.io/badge/Linux-000?style=flat-square&labelColor=0B0E14&logo=linux&logoColor=FCC624)
![Docker](https://img.shields.io/badge/Docker-000?style=flat-square&labelColor=0B0E14&logo=docker&logoColor=2496ED)
![Nginx](https://img.shields.io/badge/Nginx-000?style=flat-square&labelColor=0B0E14&logo=nginx&logoColor=009639)
![Caddy](https://img.shields.io/badge/Caddy-000?style=flat-square&labelColor=0B0E14&logo=caddy&logoColor=1F88C0)
![GitHub Actions](https://img.shields.io/badge/CI/CD-000?style=flat-square&labelColor=0B0E14&logo=githubactions&logoColor=2088FF)
![Stripe](https://img.shields.io/badge/Stripe-000?style=flat-square&labelColor=0B0E14&logo=stripe&logoColor=635BFF)

</div>

---

## <img src="https://api.iconify.design/lucide/languages.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; What I actually write

<div align="center">

![TypeScript](https://img.shields.io/badge/TypeScript-68.6_%25-3178C6?style=flat-square&labelColor=0B0E14)
![GDScript](https://img.shields.io/badge/GDScript-13.8_%25-478CBF?style=flat-square&labelColor=0B0E14)
![Java](https://img.shields.io/badge/Java-8.2_%25-EA2D2E?style=flat-square&labelColor=0B0E14)
![Dart](https://img.shields.io/badge/Dart-4.6_%25-0175C2?style=flat-square&labelColor=0B0E14)
![HTML / CSS](https://img.shields.io/badge/HTML_%2F_CSS-1.2_%25-E34F26?style=flat-square&labelColor=0B0E14)
![Python](https://img.shields.io/badge/Python-1.0_%25-3776AB?style=flat-square&labelColor=0B0E14)
![SQL](https://img.shields.io/badge/SQL-0.9_%25-4169E1?style=flat-square&labelColor=0B0E14)
![Prisma](https://img.shields.io/badge/Prisma-0.6_%25-2D3748?style=flat-square&labelColor=0B0E14)
![Shell](https://img.shields.io/badge/Shell-0.6_%25-4EAA25?style=flat-square&labelColor=0B0E14)

<sub><i>Counted across the eleven repositories behind this page — <b>2 352 221 lines</b>, private ones included. Re-derive it with <a href="tools/languages.py"><code>tools/languages.py</code></a>. A GitHub language graph would only see the public repos, which is the smaller half.</i></sub>

</div>

---

## <img src="https://api.iconify.design/lucide/badge-check.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; Certified

<div align="center">

[![Forge Network Certified](https://img.shields.io/badge/Forge_Network_Certified-Ma%C3%AEtrise_Full--Stack_%C2%B7_DevOps_%C2%B7_Syst%C3%A8mes-7C3AED?style=for-the-badge&labelColor=0B0E14)](https://forgenet.fr/verify/OPUS-2026-Z26F2D)

<br/>

![Frontend](https://img.shields.io/badge/Frontend_%C2%B7_React_%2F_Vue_%2F_Next.js_%2F_TypeScript-8%2F10-22D3EE?style=flat-square&labelColor=0B0E14)

![Backend](https://img.shields.io/badge/Backend_%C2%B7_Node.js_%2F_REST_APIs_%2F_Next.js-9%2F10-7C3AED?style=flat-square&labelColor=0B0E14)

![DevOps](https://img.shields.io/badge/DevOps_%C2%B7_Git_%2F_GitHub_%2F_CI--CD-10%2F10-22D3EE?style=flat-square&labelColor=0B0E14)

![Systems](https://img.shields.io/badge/Systems_%26_network_%C2%B7_Linux_%2F_Windows_%2F_GCP-10%2F10-7C3AED?style=flat-square&labelColor=0B0E14)

![Databases](https://img.shields.io/badge/Databases_%C2%B7_SQL_%2F_Prisma_%2F_PostgreSQL_%2F_MariaDB_%2F_Redis-9%2F10-22D3EE?style=flat-square&labelColor=0B0E14)

![SEO](https://img.shields.io/badge/Technical_SEO_%26_web_performance-10%2F10-7C3AED?style=flat-square&labelColor=0B0E14)

<br/>

<sub><b>How to read these scores?</b> <i>Each score (out of 10) measures a concrete ability — not theory learned by heart. It reflects the ability to write clean, maintainable code and to handle a production deployment autonomously. Assessments are carried out and approved by Forge Network on the basis of real, delivered projects.</i></sub>

<br/>

<sub>Verifiable at <a href="https://forgenet.fr/verify/OPUS-2026-Z26F2D">forgenet.fr/verify/OPUS-2026-Z26F2D</a></sub>

</div>

---

## <img src="https://api.iconify.design/lucide/mail.svg?color=%237C3AED&height=26" height="26" alt="" />&nbsp; Contact

<div align="center">

[![Forge](https://img.shields.io/badge/Platform-forgenet.fr-7C3AED?style=for-the-badge&labelColor=0B0E14&logo=googlechrome&logoColor=22D3EE)](https://forgenet.fr)
[![Email Pro](https://img.shields.io/badge/Pro-contact@forgenet.fr-22D3EE?style=for-the-badge&labelColor=0B0E14&logo=gmail&logoColor=white)](mailto:contact@forgenet.fr)
[![Email Perso](https://img.shields.io/badge/Personal-nightfury@nationquest.fr-7C3AED?style=for-the-badge&labelColor=0B0E14&logo=gmail&logoColor=white)](mailto:nightfury@nationquest.fr)

[![Discord](https://img.shields.io/badge/Discord-nightfury__httyd-5865F2?style=for-the-badge&labelColor=0B0E14&logo=discord&logoColor=white)](https://discord.com/users/nightfury_httyd)
[![Ko-fi](https://img.shields.io/badge/Support-Ko--fi-FF5E5B?style=for-the-badge&labelColor=0B0E14&logo=kofi&logoColor=white)](https://ko-fi.com/nationquestproject)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1B2A4A,100:0B0E14&height=120&section=footer&text=Thanks%20for%20visiting&fontColor=ffffff&fontSize=20&fontAlignY=70" width="100%" alt="footer" />
