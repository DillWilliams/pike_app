console.log("Pike frontend loaded");

function login() {
    localStorage.setItem("member_id", document.getElementById("memberId").value);
    window.location.href = "dashboard.html";
}

// LOAD EVENTS
async function loadEvents() {
    if (!document.getElementById("eventList")) return;

    const res = await fetch("http://127.0.0.1:5000/events");
    const events = await res.json();

    const list = document.getElementById("eventList");
    list.innerHTML = "";

    events.forEach(ev => {
        list.innerHTML += `
            <div class="card">
                <h3>${ev.name}</h3>
                <p><strong>Date:</strong> ${ev.date}</p>
                <p><strong>ID:</strong> ${ev.id}</p>
            </div>
        `;
    });
}
loadEvents();

// ATTENDANCE SUBMISSION
if (document.getElementById("attendanceForm")) {
    document.getElementById("attendanceForm").addEventListener("submit", async function(e) {
        e.preventDefault();

        const memberId = document.getElementById("member_id").value;
        const eventId = document.getElementById("event_id").value;

        const response = await fetch("http://127.0.0.1:5000/attendance", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ member_id: memberId, event_id: eventId })
        });

        const data = await response.json();
        const msg = document.getElementById("successMessage");

        msg.innerText = data.message;
        msg.style.display = "block";

        setTimeout(() => msg.style.display = "none", 4000);
    });
}

// LOAD POINTS
async function loadPoints() {
    if (!document.getElementById("pointsList")) return;

    const res = await fetch("http://127.0.0.1:5000/points");
    const points = await res.json();

    const list = document.getElementById("pointsList");
    list.innerHTML = "";

    points.forEach(row => {
        list.innerHTML += `
            <div class="card">
                <h3>Member ID: ${row.member_id}</h3>
                <p><strong>Points:</strong> ${row.points}</p>
            </div>
        `;
    });
}
loadPoints();


