function areaCirculo(radio) {
  return Math.PI * radio * radio;
}

function areaRectangulo(base, altura) {
  return base * altura;
}

function areaTriangulo(base, altura) {
  return (base * altura) / 2;
}

function areaTrapecio(baseMayor, baseMenor, altura) {
  return ((baseMayor + baseMenor) * altura) / 2;
}

function areaOctagono(lado) {
  return 2 * (1 + Math.sqrt(2)) * lado * lado;
}

function perimetroCirculo(radio) {
  return 2 * Math.PI * radio;
}

function perimetroRectangulo(base, altura) {
  return 2 * (base + altura);
}

function perimetroTriangulo(base, altura) {
  const lado = Math.sqrt((base / 2) ** 2 + altura ** 2);
  return 2 * lado + base;
}

function perimetroTrapecio(baseMayor, baseMenor, altura) {
  const lado = Math.sqrt(((baseMayor - baseMenor) / 2) ** 2 + altura ** 2);
  return baseMayor + baseMenor + 2 * lado;
}

function perimetroOctagono(lado) {
  return 8 * lado;
}

module.exports = {areaCirculo, areaRectangulo, areaTriangulo, areaTrapecio, areaOctagono,perimetroCirculo, perimetroRectangulo, perimetroTriangulo, perimetroTrapecio,
  perimetroOctagono
};