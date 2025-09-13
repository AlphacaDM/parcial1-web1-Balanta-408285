// storage.js
const fs = require("fs");
const archivoHistorial = "historial.txt";

function escribirHistorial(texto) {
  fs.appendFileSync(archivoHistorial, texto + "\n", "utf-8");
}

function leerHistorial() {
  if (!fs.existsSync(archivoHistorial)) return [];
  return fs.readFileSync(archivoHistorial, "utf-8").split("\n").filter(Boolean);
}

module.exports = { escribirHistorial, leerHistorial };
