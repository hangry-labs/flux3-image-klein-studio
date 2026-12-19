<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.md">English</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.nb.md">Norsk bokmål</a> · <strong>Polski</strong> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.ja.md">日本語</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.zh.md">简体中文</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.es.md">Español</a></p>

Twórz i edytuj obrazy lokalnie za pomocą FLUX.3 Image Klein. Korzystaj ze Studio w przeglądarce, interfejsu obrazów zgodnego z OpenAI lub MCP.

## Szybki start

Potrzebujesz Dockera z dostępem do GPU NVIDIA. Oba tryby przetestowano na RTX 5070 Ti z 16 GiB VRAM. Domyślny jest GGUF Q4. Nunchaku Lite NVFP4 wymaga zgodnego środowiska Blackwell.

Gdy tag `latest` będzie dostępny w Docker Hub, uruchom Studio poniższym poleceniem. [Tagi Docker Hub](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [Budowanie ze źródeł](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

Otwórz **http://localhost:7861/pl**. Przed pierwszą generacją przeczytaj warunki użycia modelu. Przy pierwszym użyciu danego trybu pliki modelu w ustalonej wersji są pobierane do trwałego woluminu. Tagi `latest` i `latest_tiny` wskazują ten sam obraz kontenera. [Warunki modelu](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## Generowanie i edycja

Zacznij od rozdzielczości 1024×1024 i czterech kroków. Opisz obiekt, otoczenie i oświetlenie. Prześlij obraz referencyjny lub edytuj wygenerowany wynik. Opisz zmianę, porównaj wynik z obrazem referencyjnym i użyj wyniku jako punktu wyjścia do kolejnej edycji.

Włącz zapis w Galerii przed generowaniem, aby zachować obraz i jego ustawienia. Niezapisane podglądy są tymczasowe. Obrazy można pobrać jako PNG, bezstratny WebP lub JPEG. W panelu System wybierz tryb i ustaw czas bezczynności modelu. Kafelkowanie VAE jest domyślnie wyłączone. Możesz je włączyć dla wszystkich zadań lub wybranych rozdzielczości. Kafelkowanie oszczędza VRAM i może zmieniać kolory.

## Pliki i pamięć

Przy wymianie kontenera zachowaj wolumin `flux3_image_klein_studio_data` montowany pod `/app/persistent`. Zawiera pliki modeli i ustawienia. Polecenie `docker run` zapisuje w nim również obrazy z Galerii. Compose zapisuje wyniki w lokalnym katalogu `outputs/`.

## Aplikacje i agenty

Interfejs obrazów znajduje się pod `/v1` i używa nazwy modelu `flux3-image-klein`. MCP działa pod `/mcp/`. Przeglądarka i interfejsy API korzystają ze wspólnej kolejki GPU. [Integracja HTTP i MCP](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## Warunki i licencje

Generowanie odbywa się lokalnie. Kod Studio jest objęty licencją Apache-2.0. Modele i komponenty zewnętrzne mają własne warunki. [Warunki modelu](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md) · [Informacje o komponentach zewnętrznych](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md)

[Opis projektu](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/README.pl.md) · [Krótki przewodnik](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/pl/README.md) · [Pomiary](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md) · [Wydania kontenera](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md)
