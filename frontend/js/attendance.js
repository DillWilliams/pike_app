// frontend/js/attendance.js

const form = document.getElementById("attendanceForm");
const resultEl = document.getElementById("resultMessage");

if (form) {
  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const firstInput = document.getElementById("first");
    const lastInput = document.getElementById("last");

    const first = firstInput ? firstInput.value.trim() : "";
    const last = lastInput ? lastInput.value.trim() : "";

    if (!first || !last) {
      if (resultEl) {
        resultEl.innerText = "Please enter both first and last name.";
      }
      return;
    }

    try {
      const res = await fetch("/attendance", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ first, last })
      });

      const data = await res.json();

      if (resultEl) {
        resultEl.innerText = data.message || "Attendance recorded.";
      }
    } catch (err) {
      if (resultEl) {
        resultEl.innerText = "There was an error submitting attendance.";
      }
    }
  });
}