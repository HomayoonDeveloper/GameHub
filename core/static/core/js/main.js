
document.addEventListener("DOMContentLoaded", () => {
    // Automatically dismiss Django messages after 6 seconds.
    document.querySelectorAll(".alert").forEach(alert => {
        setTimeout(() => {
            alert.style.transition = "opacity 0.4s ease";
            alert.style.opacity = "0";

            setTimeout(() => alert.remove(), 400);
        }, 6000);
    });
});
