(function () {
    const theme = localStorage.getItem("theme");

    if (theme === "dark" || theme === "light") {
        document.documentElement.setAttribute("data-theme", theme);
    } else {
        const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
        document.documentElement.setAttribute(
            "data-theme",
            prefersDark ? "dark" : "light"
        );
    }
})();

function setTheme(mode) {
    if (mode === "dark" || mode === "light") {
        localStorage.setItem("theme", mode);
        document.documentElement.setAttribute("data-theme", mode);
    } else {
        localStorage.removeItem("theme");

        const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
        document.documentElement.setAttribute(
            "data-theme",
            prefersDark ? "dark" : "light"
        );
    }
}
