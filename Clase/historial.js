// historial.js
const { escribirHistorial, leerHistorial } = require("./storage");

function guardarOperacion(operacion, resultado) {
  const registro = `${new Date().toLocaleString()} - ${operacion} = ${resultado}`;
  escribirHistorial(registro);
}

function mostrarHistorial() {
  console.log("\n Historial de operaciones:");
  const historial = leerHistorial();
  if (historial.length === 0) {
    console.log(" (Vacío)");
  } else {
    historial.forEach((linea, index) => console.log(`${index + 1}. ${linea}`));
  }
}

module.exports = { guardarOperacion, mostrarHistorial };
