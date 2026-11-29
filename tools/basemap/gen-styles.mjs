// Styles du fond de carte hors ligne (Protomaps), en clair et en sombre, pour chaque langue de l'appli.
// Les adresses PMTILES, GLYPHS et SPRITE sont remplacées par l'appli par des fichiers du téléphone.
import { writeFileSync } from "node:fs";
import { layers, namedFlavor } from "@protomaps/basemaps";

const out = process.argv[2] ?? ".";
for (const flavor of ["light", "dark"]) {
  for (const lang of ["fr", "en", "ar"]) {
    const style = {
      version: 8,
      name: `masar-${flavor}-${lang}`,
      glyphs: "GLYPHS/{fontstack}/{range}.pbf",
      sprite: `SPRITE/${flavor}`,
      sources: {
        protomaps: { type: "vector", url: "PMTILES", attribution: "© OpenStreetMap, Protomaps" },
      },
      layers: layers("protomaps", namedFlavor(flavor), { lang }),
    };
    writeFileSync(`${out}/style-${flavor}-${lang}.json`, JSON.stringify(style));
  }
}
console.log("styles écrits dans", out);
