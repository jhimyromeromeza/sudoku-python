// ===============================
// Sudoku Solver
// ===============================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Aplicación iniciada");

    // -----------------------------
    // Confirmación al generar Sudoku
    // -----------------------------
    const generar = document.querySelector("form[action='/generar']");

    if (generar) {

        generar.addEventListener("submit", function () {

            console.log("Generando Sudoku...");

        });

    }

    // -----------------------------
    // Botones resolver
    // -----------------------------
    const botones = document.querySelectorAll("form[action='/resolver']");

    botones.forEach(function (formulario) {

        formulario.addEventListener("submit", function () {

            let boton = formulario.querySelector("button");

            boton.disabled = true;

            boton.innerHTML = "Resolviendo...";

        });

    });

});