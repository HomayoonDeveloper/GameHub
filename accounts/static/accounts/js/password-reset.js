document.addEventListener("DOMContentLoaded", () => {

    // =====================================
    // Password Visibility Toggle
    // =====================================

    document.querySelectorAll("[data-toggle-password]").forEach(button => {

        button.addEventListener("click", () => {

            const wrapper = button.closest(".password-input-wrapper");
            const input = wrapper?.querySelector("input");

            if (!input) return;

            const isPassword = input.type === "password";

            input.type = isPassword ? "text" : "password";
            button.textContent = isPassword ? "مخفی کردن" : "نمایش";

            button.setAttribute(
                "aria-label",
                isPassword ? "مخفی کردن رمز عبور" : "نمایش رمز عبور"
            );

        });

    });


    // =====================================
    // Password Strength
    // =====================================

    const passwordInput = document.querySelector(
        "#id_new_password1"
    );

    const strengthBar = document.querySelector(
        "[data-strength-bar]"
    );

    const strengthText = document.querySelector(
        "[data-strength-text]"
    );

    function checkPasswordStrength(password) {

        let score = 0;

        if (password.length >= 8) score++;
        if (password.length >= 12) score++;
        if (/[a-z]/.test(password)) score++;
        if (/[A-Z]/.test(password)) score++;
        if (/[0-9]/.test(password)) score++;
        if (/[^a-zA-Z0-9]/.test(password)) score++;

        return score;

    }

    function updatePasswordStrength() {

        if (!passwordInput || !strengthBar || !strengthText) {
            return;
        }

        const password = passwordInput.value;
        const score = checkPasswordStrength(password);

        const percentage = (score / 6) * 100;

        strengthBar.style.width = `${percentage}%`;

        if (!password) {
            strengthText.textContent = "قدرت رمز عبور";
        } else if (score <= 2) {
            strengthText.textContent = "رمز ضعیف";
        } else if (score <= 4) {
            strengthText.textContent = "رمز متوسط";
        } else {
            strengthText.textContent = "رمز قوی";
        }

    }

    passwordInput?.addEventListener(
        "input",
        updatePasswordStrength
    );


    // =====================================
    // Password Match Validation
    // =====================================

    const confirmPasswordInput = document.querySelector(
        "#id_new_password2"
    );

    const matchMessage = document.querySelector(
        "[data-password-match]"
    );

    function checkPasswordMatch() {

        if (
            !passwordInput ||
            !confirmPasswordInput ||
            !matchMessage
        ) {
            return;
        }

        const password = passwordInput.value;
        const confirmation = confirmPasswordInput.value;

        matchMessage.classList.remove("match", "mismatch");

        if (!confirmation) {
            matchMessage.textContent = "";
            return;
        }

        if (password === confirmation) {
            matchMessage.textContent = "رمزهای عبور یکسان هستند.";
            matchMessage.classList.add("match");
        } else {
            matchMessage.textContent = "رمزهای عبور یکسان نیستند.";
            matchMessage.classList.add("mismatch");
        }

    }

    passwordInput?.addEventListener(
        "input",
        checkPasswordMatch
    );

    confirmPasswordInput?.addEventListener(
        "input",
        checkPasswordMatch
    );


    // =====================================
    // Form Submission Feedback
    // =====================================

    document.querySelectorAll("[data-reset-form]").forEach(form => {

        form.addEventListener("submit", () => {

            const submitButton = form.querySelector(
                "[data-submit-button]"
            );

            if (!submitButton) return;

            submitButton.disabled = true;
            submitButton.textContent = "در حال پردازش...";

        });

    });

});
