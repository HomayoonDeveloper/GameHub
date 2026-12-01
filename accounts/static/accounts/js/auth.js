
document.addEventListener("DOMContentLoaded", () => {

    // Show / hide password
    const passwordButtons = document.querySelectorAll(
        "[data-password-toggle]"
    );

    passwordButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const wrapper = button.closest(".password-wrapper");
            const input = wrapper?.querySelector("input");

            if (!input) return;

            const isPassword = input.type === "password";

            input.type = isPassword ? "text" : "password";

            const label = button.querySelector("span");

            if (label) {
                label.textContent = isPassword ? "مخفی" : "نمایش";
            }

            button.setAttribute(
                "aria-label",
                isPassword ? "مخفی کردن رمز عبور" : "نمایش رمز عبور"
            );
        });
    });

});
