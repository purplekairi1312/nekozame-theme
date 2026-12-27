// nekozame for slskd: the colors are made for slskd's dark mode, so the page
// starts in it. the Theme button in the menu still switches, and is remembered.
if (localStorage.getItem("slskd-theme") === null) {
    localStorage.setItem("slskd-theme", "dark");
}
// slskd only turns dark mode on once you are logged in: this covers the login page
if (localStorage.getItem("slskd-theme") === "dark") {
    document.documentElement.classList.add("dark");
}
