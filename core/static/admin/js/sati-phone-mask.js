// sati-phone-mask.js
// Mascara brasileira de telefone aplicada no campo do perfil do Cliente.
// Apenas presentacao: o backend normaliza para digitos ao salvar.
// Ex.: "(24) 99989-5647".
(function () {
    "use strict";

    var input = document.getElementById("id_phone");
    if (!input) return;

    function mask(value) {
        var d = (value || "").replace(/\D/g, "").slice(0, 11);
        if (!d) return "";
        if (d.length <= 2) return "(" + d;
        if (d.length <= 6) return "(" + d.slice(0, 2) + ") " + d.slice(2);
        if (d.length <= 10) return "(" + d.slice(0, 2) + ") " + d.slice(2, 6) + "-" + d.slice(6);
        return "(" + d.slice(0, 2) + ") " + d.slice(2, 7) + "-" + d.slice(7);
    }

    input.addEventListener("input", function () {
        var masked = mask(input.value);
        if (input.value !== masked) input.value = masked;
    });
})();