(function () {
  "use strict";
  if (window.TeacherTheme) return;
  var key = "scheduleTeacherTheme";
  var root = document.documentElement;
  var theme = "light";
  try { if (localStorage.getItem(key) === "dark") theme = "dark"; } catch (_) { /* Storage is optional. */ }
  var icons = '<span class="teacher-theme-track" aria-hidden="true">' +
    '<span class="teacher-theme-thumb"></span>' +
    '<svg class="teacher-theme-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg>' +
    '<svg class="teacher-theme-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.5 13.2A8.8 8.8 0 0 1 10.8 3.5a8.8 8.8 0 1 0 9.7 9.7Z"/></svg></span>';
  function apply(next) {
    theme = next === "dark" ? "dark" : "light";
    root.dataset.teacherTheme = theme;
    if (document.body) document.body.classList.toggle("dark-theme", theme === "dark");
    document.querySelectorAll('.teacher-theme-switch input').forEach(function (input) { input.checked = theme === "dark"; });
    document.dispatchEvent(new CustomEvent("teacher-theme-change", { detail: { theme: theme } }));
  }
  function enhance(input) {
    var label = input.closest("label");
    if (!label || label.dataset.teacherThemeReady) return;
    // Preserve the parent: only this control's presentation changes.
    label.classList.remove("theme-toggle", "theme-control");
    label.classList.add("teacher-theme-switch");
    label.replaceChildren(input);
    input.setAttribute("aria-label", root.lang.toLowerCase().startsWith("es") ? "Modo oscuro" : "Dark mode");
    input.checked = theme === "dark";
    label.insertAdjacentHTML("beforeend", icons);
    label.dataset.teacherThemeReady = "true";
    input.addEventListener("change", function () {
      apply(input.checked ? "dark" : "light");
      try { localStorage.setItem(key, theme); } catch (_) { /* Keep the in-memory selection. */ }
    });
  }
  function createSwitch() {
    var label = document.createElement("label");
    var input = document.createElement("input");
    input.type = "checkbox"; input.id = "dark-mode-toggle";
    label.htmlFor = input.id; label.append(input); enhance(input);
    return label;
  }
  function initialize() {
    if (!document.body) return;
    // Dynamic renderers use createSwitch; also cover their empty/error states.
    if (!document.getElementById("dark-mode-toggle")) {
      var placement = document.createElement("div");
      placement.className = "teacher-theme-placement";
      placement.append(createSwitch());
      (document.querySelector('[data-teacher-theme-container]') || document.body).prepend(placement);
    }
    document.querySelectorAll("#dark-mode-toggle").forEach(enhance);
    apply(theme);
  }
  window.TeacherTheme = { initialize: initialize, createSwitch: createSwitch, getTheme: function () { return theme; } };
  apply(theme); // Synchronous head script: select the palette before first paint.
  window.addEventListener("storage", function (event) {
    if (event.key === key || event.key === null) apply(event.newValue === "dark" ? "dark" : "light");
  });
  document.addEventListener("class-schedule-rendered", initialize);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initialize, { once: true });
  else initialize();
}());
