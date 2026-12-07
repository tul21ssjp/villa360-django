document.addEventListener("DOMContentLoaded", function () {
    const forms = document.querySelectorAll("form");
    forms.forEach((form) => {
        form.addEventListener("submit", function () {
            const btn = form.querySelector("button[type='submit']");
            if (btn && !form.hasAttribute("data-no-disable")) {
                btn.classList.add("disabled");
            }
        });
    });
});
