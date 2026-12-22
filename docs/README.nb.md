# Hangry Labs Image Studio

<p align="center"><a href="../README.md">English</a> · <strong>Norsk bokmål</strong> · <a href="README.pl.md">Polski</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh.md">简体中文</a> · <a href="README.es.md">Español</a></p>

<p align="center"><img src="../assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

Lag og rediger bilder lokalt med FLUX.3 Image Klein. Bruk Studio i nettleseren, det OpenAI-kompatible bilde-API-et eller MCP.

## Kom raskt i gang

Du trenger Docker med NVIDIA GPU-støtte. Begge kjøremiljøene er testet med RTX 5070 Ti og 16 GiB VRAM. GGUF Q4 er standard. Nunchaku Lite NVFP4 krever et kompatibelt Blackwell-miljø.

Når `latest` er tilgjengelig på Docker Hub, kan du starte Studio med kommandoen nedenfor. [Docker Hub-tagger](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

Åpne **http://localhost:7861/nb**. Les modellvilkårene før første generering. Første gang du bruker et kjøremiljø, lastes de låste modellfilene ned til det permanente volumet. `latest` og `latest_tiny` viser til samme containerbilde. [Modellvilkår](../licenses/models/README.md)

### Bygg fra kildekoden

Kjør denne kommandoen fra roten av kildekoden for å bygge og starte Studio.

```shell
docker compose up --build -d studio
```

Hvis Task er installert, kan du bruke `task ui`.

Åpne **http://localhost:7861/nb**.

## Generering og redigering

Start med 1024×1024 og 16 steg. Beskriv motivet, omgivelsene og lyset.

Last opp et referansebilde eller send et generert resultat til redigering. Beskriv endringen, sammenlign resultatet med referansen og bruk resultatet som utgangspunkt for neste runde.

Velg lagring i galleriet før generering for å beholde bildet og oppskriften. Forhåndsvisninger som ikke lagres, er midlertidige. Last ned PNG, tapsfri WebP eller JPEG.

Velg kjøremiljø og modellens inaktivitetstid i System. VAE-flisdeling er av som standard. Du kan slå den på for alle jobber eller for bestemte oppløsninger. Flisdeling sparer VRAM og kan endre fargene.

## Filer og minne

Behold volumet `flux3_image_klein_studio_data` på `/app/persistent` når du bytter container. Volumet beholder modellfiler og innstillinger. Med `docker run` ligger lagrede galleribilder også i volumet. Compose legger resultatene i den lokale mappen `outputs/`.

## Apper og agenter

Bilde-API-et ligger på `/v1` og bruker modellnavnet `flux3-image-klein`. MCP er tilgjengelig på `/mcp/`. Nettleseren og API-ene deler GPU-køen.

## Dokumentasjon

[Kort brukerveiledning](nb/README.md) · [Docker Hub-veiledning](dockerhub.nb.md) · [Målinger](../benchmarks/BENCHMARKS.md) · [Teknisk dokumentasjon på engelsk](README.md)

## Vilkår og lisenser

Bildegenereringen kjører lokalt. Studio-koden har Apache 2.0-NC-lisens. Modeller og tredjepartskomponenter har egne vilkår. [Modellvilkår](../licenses/models/README.md) · [Tredjepartsmerknader](../THIRD_PARTY.md)
