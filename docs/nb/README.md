# Hangry Labs Image Studio · Dokumentasjon

<p align="center"><a href="../README.md">English</a> · <strong>Norsk bokmål</strong> · <a href="../pl/README.md">Polski</a> · <a href="../ja/README.md">日本語</a> · <a href="../zh/README.md">简体中文</a> · <a href="../es/README.md">Español</a></p>

Denne veiledningen dekker de vanligste oppgavene. Detaljer om API, målinger og publisering finnes i de engelske veiledningene.

[Prosjektoversikt](../../README.nb.md) · [Docker Hub-veiledning](../dockerhub.nb.md)

## Generering og redigering

Start med 1024×1024 og fire steg. Beskriv motivet, omgivelsene og lyset.

Last opp et referansebilde eller send et generert resultat til redigering. Beskriv endringen, sammenlign resultatet med referansen og bruk resultatet som utgangspunkt for neste runde.

Velg lagring i galleriet før generering for å beholde bildet og oppskriften. Forhåndsvisninger som ikke lagres, er midlertidige. Last ned PNG, tapsfri WebP eller JPEG.

Velg kjøremiljø og modellens inaktivitetstid i System. VAE-flisdeling er av som standard. Du kan slå den på for alle jobber eller for bestemte oppløsninger. Flisdeling sparer VRAM og kan endre fargene.

## Filer og minne

Behold volumet `flux3_image_klein_studio_data` på `/app/persistent` når du bytter container. Volumet beholder modellfiler og innstillinger. Med `docker run` ligger lagrede galleribilder også i volumet. Compose legger resultatene i den lokale mappen `outputs/`.

## Apper og agenter

Bilde-API-et ligger på `/v1` og bruker modellnavnet `flux3-image-klein`. MCP er tilgjengelig på `/mcp/`. Nettleseren og API-ene deler GPU-køen. [HTTP- og MCP-integrasjon](../agent-api.md)

## Teknisk dokumentasjon på engelsk

- [Studio i nettleseren](../studio.md)
- [HTTP- og MCP-integrasjon](../agent-api.md)
- [Målinger](../benchmarks.md)
- [Containerutgivelser](../RELEASING.md)

## Vilkår og lisenser

Bildegenereringen kjører lokalt. Studio-koden har Apache-2.0-lisens. Modeller og tredjepartskomponenter har egne vilkår. [Modellvilkår](../../licenses/models/README.md) · [Tredjepartsmerknader](../../THIRD_PARTY.md)
