const readline = require("readline");
const {
  areaCirculo,
  areaRectangulo,
  areaTriangulo,
  areaTrapecio,
  areaOctagono,
  perimetroCirculo,
  perimetroRectangulo,
  perimetroTriangulo,
  perimetroTrapecio,
  perimetroOctagono
} = require("./operaciones");
const { guardarOperacion, mostrarHistorial } = require("./historial");

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function mostrarMenu() {
  console.log("\n=== Calculadora de Áreas y Perímetros ===");
  console.log("1. Círculo");
  console.log("2. Rectángulo");
  console.log("3. Triángulo");
  console.log("4. Trapecio");
  console.log("5. Octágono");
  console.log("6. Ver historial");
  console.log("7. Salir");

  rl.question("Elige una opción: ", manejarOpcion);
}

function seleccionarOperacion(figura, calcularArea, calcularPerimetro) {
  console.log("\n¿Qué deseas calcular?");
  console.log("1. Área");
  console.log("2. Perímetro");

  rl.question("Selecciona una opción: ", (op) => {
    if (op === "1") {
      calcularArea();
    } else if (op === "2") {
      calcularPerimetro();
    } else {
      console.log("❌ Opción no válida");
      mostrarMenu();
    }
  });
}

function manejarOpcion(opcion) {
  switch (opcion) {
    case "1":
      rl.question("Ingresa el radio: ", (radio) => {
        radio = parseFloat(radio);
        seleccionarOperacion("Círculo",
          () => {
            const resultado = areaCirculo(radio);
            console.log(`Área del círculo: ${resultado.toFixed(2)}`);
            guardarOperacion(`Área círculo (radio=${radio})`, resultado.toFixed(2));
            mostrarMenu();
          },
          () => {
            const resultado = perimetroCirculo(radio);
            console.log(`Perímetro del círculo: ${resultado.toFixed(2)}`);
            guardarOperacion(`Perímetro círculo (radio=${radio})`, resultado.toFixed(2));
            mostrarMenu();
          }
        );
      });
      break;

    case "2":
      rl.question("Ingresa la base: ", (base) => {
        rl.question("Ingresa la altura: ", (altura) => {
          base = parseFloat(base);
          altura = parseFloat(altura);
          seleccionarOperacion("Rectángulo",
            () => {
              const resultado = areaRectangulo(base, altura);
              console.log(`Área del rectángulo: ${resultado.toFixed(2)}`);
              guardarOperacion(`Área rectángulo (base=${base}, altura=${altura})`, resultado.toFixed(2));
              mostrarMenu();
            },
            () => {
              const resultado = perimetroRectangulo(base, altura);
              console.log(`Perímetro del rectángulo: ${resultado.toFixed(2)}`);
              guardarOperacion(`Perímetro rectángulo (base=${base}, altura=${altura})`, resultado.toFixed(2));
              mostrarMenu();
            }
          );
        });
      });
      break;

    case "3":
      rl.question("Ingresa la base: ", (base) => {
        rl.question("Ingresa la altura: ", (altura) => {
          base = parseFloat(base);
          altura = parseFloat(altura);
          seleccionarOperacion("Triángulo",
            () => {
              const resultado = areaTriangulo(base, altura);
              console.log(`Área del triángulo: ${resultado.toFixed(2)}`);
              guardarOperacion(`Área triángulo (base=${base}, altura=${altura})`, resultado.toFixed(2));
              mostrarMenu();
            },
            () => {
              const resultado = perimetroTriangulo(base, altura);
              console.log(`Perímetro del triángulo (isósceles): ${resultado.toFixed(2)}`);
              guardarOperacion(`Perímetro triángulo (base=${base}, altura=${altura})`, resultado.toFixed(2));
              mostrarMenu();
            }
          );
        });
      });
      break;

    case "4":
      rl.question("Ingresa la base mayor: ", (baseMayor) => {
        rl.question("Ingresa la base menor: ", (baseMenor) => {
          rl.question("Ingresa la altura: ", (altura) => {
            baseMayor = parseFloat(baseMayor);
            baseMenor = parseFloat(baseMenor);
            altura = parseFloat(altura);
            seleccionarOperacion("Trapecio",
              () => {
                const resultado = areaTrapecio(baseMayor, baseMenor, altura);
                console.log(`Área del trapecio: ${resultado.toFixed(2)}`);
                guardarOperacion(`Área trapecio (base mayor=${baseMayor}, base menor=${baseMenor}, altura=${altura})`, resultado.toFixed(2));
                mostrarMenu();
              },
              () => {
                const resultado = perimetroTrapecio(baseMayor, baseMenor, altura);
                console.log(`Perímetro del trapecio (isósceles): ${resultado.toFixed(2)}`);
                guardarOperacion(`Perímetro trapecio (base mayor=${baseMayor}, base menor=${baseMenor}, altura=${altura})`, resultado.toFixed(2));
                mostrarMenu();
              }
            );
          });
        });
      });
      break;

    case "5":
      rl.question("Ingresa el lado del octágono: ", (lado) => {
        lado = parseFloat(lado);
        seleccionarOperacion("Octágono",
          () => {
            const resultado = areaOctagono(lado);
            console.log(`Área del octágono: ${resultado.toFixed(2)}`);
            guardarOperacion(`Área octágono (lado=${lado})`, resultado.toFixed(2));
            mostrarMenu();
          },
          () => {
            const resultado = perimetroOctagono(lado);
            console.log(`Perímetro del octágono: ${resultado.toFixed(2)}`);
            guardarOperacion(`Perímetro octágono (lado=${lado})`, resultado.toFixed(2));
            mostrarMenu();
          }
        );
      });
      break;

    case "6":
      mostrarHistorial();
      mostrarMenu();
      break;

    case "7":
      console.log("👋 Saliendo del programa...");
      rl.close();
      break;

    default:
      console.log("❌ Opción no válida");
      mostrarMenu();
      break;
  }
}

mostrarMenu();