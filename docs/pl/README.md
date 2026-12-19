# Hangry Labs Image Studio · Dokumentacja

<p align="center"><a href="../README.md">English</a> · <a href="../nb/README.md">Norsk bokmål</a> · <strong>Polski</strong> · <a href="../ja/README.md">日本語</a> · <a href="../zh/README.md">简体中文</a> · <a href="../es/README.md">Español</a></p>

Ten przewodnik obejmuje najczęstsze zadania. Szczegóły dotyczące API, pomiarów i publikacji znajdziesz w przewodnikach po angielsku.

[Opis projektu](../../README.pl.md) · [Przewodnik Docker Hub](../dockerhub.pl.md)

## Generowanie i edycja

Zacznij od rozdzielczości 1024×1024 i czterech kroków. Opisz obiekt, otoczenie i oświetlenie.

Prześlij obraz referencyjny lub edytuj wygenerowany wynik. Opisz zmianę, porównaj wynik z obrazem referencyjnym i użyj wyniku jako punktu wyjścia do kolejnej edycji.

Włącz zapis w Galerii przed generowaniem, aby zachować obraz i jego ustawienia. Niezapisane podglądy są tymczasowe. Obrazy można pobrać jako PNG, bezstratny WebP lub JPEG.

W panelu System wybierz tryb i ustaw czas bezczynności modelu. Kafelkowanie VAE jest domyślnie wyłączone. Możesz je włączyć dla wszystkich zadań lub wybranych rozdzielczości. Kafelkowanie oszczędza VRAM i może zmieniać kolory.

## Pliki i pamięć

Przy wymianie kontenera zachowaj wolumin `flux3_image_klein_studio_data` montowany pod `/app/persistent`. Zawiera pliki modeli i ustawienia. Polecenie `docker run` zapisuje w nim również obrazy z Galerii. Compose zapisuje wyniki w lokalnym katalogu `outputs/`.

## Aplikacje i agenty

Interfejs obrazów znajduje się pod `/v1` i używa nazwy modelu `flux3-image-klein`. MCP działa pod `/mcp/`. Przeglądarka i interfejsy API korzystają ze wspólnej kolejki GPU. [Integracja HTTP i MCP](../agent-api.md)

## Dokumentacja techniczna po angielsku

- [Studio w przeglądarce](../studio.md)
- [Integracja HTTP i MCP](../agent-api.md)
- [Pomiary](../benchmarks.md)
- [Wydania kontenera](../RELEASING.md)

## Warunki i licencje

Generowanie odbywa się lokalnie. Kod Studio jest objęty licencją Apache-2.0. Modele i komponenty zewnętrzne mają własne warunki. [Warunki modelu](../../licenses/models/README.md) · [Informacje o komponentach zewnętrznych](../../THIRD_PARTY.md)
