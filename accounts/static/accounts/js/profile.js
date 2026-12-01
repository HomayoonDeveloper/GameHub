
/* =========================================
   GAMEHUB - PROFILE JAVASCRIPT
========================================= */

document.addEventListener("DOMContentLoaded", () => {

    const form = document.querySelector("[data-profile-form]");

    if (!form) {
        return;
    }

    const submitButton = form.querySelector("[data-submit-button]");
    const initialData = new FormData(form);

    let isDirty = false;

    function hasChanges() {
        for (const [key, value] of initialData.entries()) {
            if (form.elements[key]?.value !== value) {
                return true;
            }
        }

        return false;
    }

    function updateFormState() {
        isDirty = hasChanges();

        if (submitButton) {
            submitButton.disabled = !isDirty;
            submitButton.textContent = isDirty
                ? "ذخیره تغییرات"
                : "تغییری ایجاد نشده";
        }
    }

    form.addEventListener("input", updateFormState);
    form.addEventListener("change", updateFormState);

    form.addEventListener("submit", () => {
        if (submitButton) {
            submitButton.disabled = true;
            submitButton.textContent = "در حال ذخیره...";
        }

        isDirty = false;
    });

    window.addEventListener("beforeunload", (event) => {
        if (isDirty && hasChanges()) {
            event.preventDefault();
            event.returnValue = "";
        }
    });

    updateFormState();

});
