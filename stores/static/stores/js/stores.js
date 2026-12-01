document.addEventListener("DOMContentLoaded", function () {
    const logoInput = document.getElementById("id_logo");
    const logoPreview = document.getElementById("logoPreview");

    if (!logoInput || !logoPreview) {
        return;
    }

    logoInput.addEventListener("change", function () {
        const file = this.files[0];

        if (!file) {
            return;
        }

        const allowedTypes = [
            "image/jpeg",
            "image/png",
            "image/webp"
        ];

        const maxSize = 3 * 1024 * 1024;

        if (!allowedTypes.includes(file.type)) {
            alert("فرمت فایل باید JPG، PNG یا WEBP باشد.");
            this.value = "";
            return;
        }

        if (file.size > maxSize) {
            alert("حجم لوگو نباید بیشتر از ۳ مگابایت باشد.");
            this.value = "";
            return;
        }

        const reader = new FileReader();

        reader.onload = function (event) {
            logoPreview.src = event.target.result;
            logoPreview.classList.remove("hidden");
        };

        reader.readAsDataURL(file);
    });
});
