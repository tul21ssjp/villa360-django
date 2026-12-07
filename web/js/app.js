function mostrarGastro(id) {
  ["bebidas", "postres", "platillos"].forEach(function (sec) {
    var el = document.getElementById(sec);
    if (el) el.classList.add("oculto");
  });
  var actual = document.getElementById(id);
  if (actual) actual.classList.remove("oculto");
}

function mostrarArtesania(id) {
  ["ceramica", "figuras", "accesorios", "cesteria"].forEach(function (sec) {
    var el = document.getElementById(sec);
    if (el) el.classList.add("oculto");
  });
  var actual = document.getElementById(id);
  if (actual) actual.classList.remove("oculto");
}
