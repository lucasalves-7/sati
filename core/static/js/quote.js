// quote.js
// Modal de captura de lead da SATI. Movido apenas por transform + opacity,
// respeita prefers-reduced-motion, trava o foco, fecha com ESC/overlay/tap e
// registra o Lead somente apos salvamento bem-sucedido no backend.
(function () {
    "use strict";

    var modal = document.querySelector("[data-quote-modal]");
    if (!modal) return;

    var form = document.getElementById("quote-form");
    var submitBtn = document.querySelector("[data-quote-submit]");
    var submitLabel = submitBtn ? submitBtn.querySelector("[data-submit-label]") : null;
    var formError = document.querySelector("[data-form-error]");
    var detailsToggle = document.querySelector("[data-quote-details-toggle]");
    var details = document.querySelector("[data-quote-details]");
    var textarea = document.querySelector("[data-quote-autosize]");
    var successLinks = document.querySelectorAll("[data-quote-wa]");

    var lastFocused = null;
    var open = false;

    var focusables = function () {
        return Array.prototype.slice.call(
            modal.querySelectorAll("a[href], button:not([disabled]), input:not([disabled]), textarea:not([disabled]), select")
        );
    };

    /* ------------------------------------------------------------------
     * Abertura e fechamento com animacao.
     * ------------------------------------------------------------------ */
    function setOpen(isOpening) {
        open = isOpening;
        if (isOpening) {
            modal.hidden = false;
            lastFocused = document.activeElement;
            document.body.classList.add("modal-locked");
            requestAnimationFrame(function () {
                requestAnimationFrame(function () {
                    modal.classList.add("is-open");
                });
            });
            var first = focusables()[0];
            if (first && first.focus) first.focus();
        } else {
            modal.classList.remove("is-open");
            document.body.classList.remove("modal-locked");
            window.setTimeout(function () {
                if (!open) modal.hidden = true;
            }, 340);
            if (lastFocused && lastFocused.focus) lastFocused.focus();
        }
    }

    modal.querySelectorAll("[data-quote-close]").forEach(function (ctl) {
        ctl.addEventListener("click", function () { setOpen(false); });
    });

    document.addEventListener("keydown", function (e) {
        if (!open) return;

        if (e.key === "Escape") {
            setOpen(false);
            return;
        }

        if (e.key === "Tab") {
            var els = focusables();
            if (!els.length) return;
            var first = els[0];
            var last = els[els.length - 1];
            if (e.shiftKey && document.activeElement === first) {
                e.preventDefault();
                last.focus();
            } else if (!e.shiftKey && document.activeElement === last) {
                e.preventDefault();
                first.focus();
            }
        }
    });

    document.querySelectorAll("[data-quote-open]").forEach(function (trigger) {
        trigger.addEventListener("click", function (e) {
            e.preventDefault();
            setOpen(true);
        });
    });

    /* ------------------------------------------------------------------
     * Detalhes opcionais — revela o textarea com auto-expansao.
     * ------------------------------------------------------------------ */
    function setInert() {
        var checked = detailsToggle ? detailsToggle.checked : true;
        details.inert = !checked;
    }

    function syncDetails() {
        var checked = detailsToggle ? detailsToggle.checked : false;
        if (!checked) {
            details.classList.remove("is-open");
            window.setTimeout(function () {
                if (!detailsToggle.checked) details.hidden = true;
            }, 320);
            return;
        }
        details.hidden = false;
        requestAnimationFrame(function () {
            details.classList.add("is-open");
        });
    }

    if (detailsToggle && details) {
        setInert();
        detailsToggle.addEventListener("change", function () {
            setInert();
            syncDetails();
        });
    }

    if (textarea) {
        var autosize = function () {
            textarea.style.height = "auto";
            textarea.style.height = textarea.scrollHeight + "px";
        };
        textarea.addEventListener("input", autosize);
    }

    /* ------------------------------------------------------------------
     * Telefone — mascara brasileira aplicada enquanto o usuario digita.
     * Somente formatacao (presentacao): o backend normaliza para digitos
     * antes de salvar no banco. Ex.: "(24) 99924-8676".
     * ------------------------------------------------------------------ */
    var phoneInput = form ? form.elements.phone : null;

    function applyPhoneMask(value) {
        var d = (value || "").replace(/\D/g, "").slice(0, 11);
        if (!d) return "";
        if (d.length <= 2) return "(" + d;
        if (d.length <= 6) return "(" + d.slice(0, 2) + ") " + d.slice(2);
        if (d.length <= 10) return "(" + d.slice(0, 2) + ") " + d.slice(2, 6) + "-" + d.slice(6);
        return "(" + d.slice(0, 2) + ") " + d.slice(2, 7) + "-" + d.slice(7);
    }

    if (phoneInput) {
        phoneInput.addEventListener("input", function () {
            var masked = applyPhoneMask(phoneInput.value);
            if (phoneInput.value !== masked) phoneInput.value = masked;
        });
    }

    /* ------------------------------------------------------------------
     * Validacao e envio.
     * ------------------------------------------------------------------ */
    function validate(data) {
        var errs = {};
        if (!data.name) errs.name = "Preencha o seu nome.";
        if (!data.phone) errs.phone = "Informe o seu WhatsApp.";
        else if (data.phone.replace(/\D/g, "").length < 8) errs.phone = "Informe um WhatsApp válido.";
        if (!data.city) errs.city = "Informe a cidade do projeto.";
        if (!data.project_type) errs.project_type = "Selecione o tipo de projeto.";
        if (!data.interests.length) errs.interests = "Selecione ao menos um interesse.";
        return errs;
    }

    function collect() {
        var radio = form.querySelector('input[name="project_type"]:checked');
        return {
            name: form.elements.name.value.trim(),
            phone: form.elements.phone.value.trim(),
            city: form.elements.city.value.trim(),
            project_type: radio ? radio.value : "",
            interests: Array.prototype.slice.call(
                form.querySelectorAll('input[name="interests"]:checked')
            ).map(function (c) { return c.value; }),
            description: (textarea ? textarea.value.trim() : "") || ""
        };
    }

    function markField(selector, message) {
        var field = form.querySelector(selector);
        if (!field) return;
        field.classList.add("has-error");
        var err = field.querySelector("[data-error]");
        if (err) err.textContent = message || "";
    }

    function clearErrors() {
        form.querySelectorAll(".quote__field.has-error").forEach(function (f) {
            f.classList.remove("has-error");
        });
        if (formError) {
            formError.hidden = true;
            formError.textContent = "";
        }
    }

    function applyErrors(errs) {
        clearErrors();
        markField('[data-field="name"]', errs.name);
        markField('[data-field="phone"]', errs.phone);
        markField('[data-field="city"]', errs.city);
        markField('[data-field="project_type"]', errs.project_type);
        markField('[data-field="interests"]', errs.interests);
        if (errs.__all__ && formError) {
            formError.textContent = errs.__all__;
            formError.hidden = false;
        }
        var firstBad = form.querySelector(".quote__field.has-error input, .quote__field.has-error textarea");
        if (firstBad) firstBad.focus();
    }

    function setLoading(loading) {
        submitBtn.classList.toggle("is-loading", loading);
        submitBtn.disabled = loading;
        submitLabel.textContent = loading ? "Enviando..." : "Solicitar orçamento";
        submitBtn.setAttribute("aria-busy", String(loading));
    }

    function showSuccess(url) {
        document.querySelector('[data-quote-view="form"]').hidden = true;
        document.querySelector('[data-quote-view="success"]').hidden = false;
        successLinks.forEach(function (a) { a.href = url; });
        var firstAction = document.querySelector('[data-quote-view="success"] .btn');
        if (firstAction && firstAction.focus) firstAction.focus();
    }

    function csrf() {
        var input = modal.querySelector("[name=csrfmiddlewaretoken]");
        if (input && input.value) return input.value;
        var cookies = document.cookie.split(";");
        for (var i = 0; i < cookies.length; i++) {
            var parts = cookies[i].trim().split("=");
            if (parts[0] === "csrftoken") return decodeURIComponent(parts.slice(1).join("="));
        }
        return "";
    }

    if (form) {
        form.addEventListener("submit", function (e) {
            e.preventDefault();
            if (submitBtn.disabled) return;

            var data = collect();
            var errs = validate(data);
            if (Object.keys(errs).length) {
                applyErrors(errs);
                return;
            }

            clearErrors();
            setLoading(true);

            fetch("/lead/", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrf()
                },
                body: JSON.stringify(data)
            })
                .then(function (res) {
                    return res.json().catch(function () { return {}; }).then(function (body) {
                        return { ok: res.ok, body: body };
                    });
                })
                .then(function (result) {
                    if (!result.ok) throw result.body || { __all__: "Não foi possível enviar." };
                    setLoading(false);
                    form.reset();
                    showSuccess(result.body.whatsapp_url);
                })
                .catch(function (err) {
                    setLoading(false);
                    applyErrors(err.errors || { __all__: "Não foi possível enviar sua solicitação. Tente novamente." });
                });
        });

        form.addEventListener("input", function (e) {
            var field = e.target.closest(".quote__field");
            if (field) field.classList.remove("has-error");
        });
    }
})();