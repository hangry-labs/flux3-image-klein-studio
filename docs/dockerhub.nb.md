<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.md">English</a> · <strong>Norsk bokmål</strong> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.pl.md">Polski</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.ja.md">日本語</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.zh.md">简体中文</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.es.md">Español</a></p>

Lag og rediger bilder lokalt med FLUX.3 Image Klein. Bruk Studio i nettleseren, det OpenAI-kompatible bilde-API-et eller MCP.

## Kom raskt i gang

Du trenger Docker med NVIDIA GPU-støtte. Begge kjøremiljøene er testet med RTX 5070 Ti og 16 GiB VRAM. GGUF Q4 er standard. Nunchaku Lite NVFP4 krever et kompatibelt Blackwell-miljø.

Når `latest` er tilgjengelig på Docker Hub, kan du starte Studio med kommandoen nedenfor. [Docker Hub-tagger](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [Bygg fra kildekoden](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

Åpne **http://localhost:7861/nb**. Les modellvilkårene før første generering. Første gang du bruker et kjøremiljø, lastes de låste modellfilene ned til det permanente volumet. `latest` og `latest_tiny` viser til samme containerbilde. [Modellvilkår](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## Generering og redigering

Start med 1024×1024 og fire steg. Beskriv motivet, omgivelsene og lyset. Last opp et referansebilde eller send et generert resultat til redigering. Beskriv endringen, sammenlign resultatet med referansen og bruk resultatet som utgangspunkt for neste runde.

Velg lagring i galleriet før generering for å beholde bildet og oppskriften. Forhåndsvisninger som ikke lagres, er midlertidige. Last ned PNG, tapsfri WebP eller JPEG. Velg kjøremiljø og modellens inaktivitetstid i System. VAE-flisdeling er av som standard. Du kan slå den på for alle jobber eller for bestemte oppløsninger. Flisdeling sparer VRAM og kan endre fargene.

## Filer og minne

Behold volumet `flux3_image_klein_studio_data` på `/app/persistent` når du bytter container. Volumet beholder modellfiler og innstillinger. Med `docker run` ligger lagrede galleribilder også i volumet. Compose legger resultatene i den lokale mappen `outputs/`.

## Apper og agenter

Bilde-API-et ligger på `/v1` og bruker modellnavnet `flux3-image-klein`. MCP er tilgjengelig på `/mcp/`. Nettleseren og API-ene deler GPU-køen. [HTTP- og MCP-integrasjon](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## Vilkår og lisenser

Bildegenereringen kjører lokalt. Studio-koden har Apache-2.0-lisens. Modeller og tredjepartskomponenter har egne vilkår. [Modellvilkår](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md) · [Tredjepartsmerknader](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md)

[Prosjektoversikt](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/README.nb.md) · [Kort brukerveiledning](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/nb/README.md) · [Målinger](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md) · [Containerutgivelser](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md)
