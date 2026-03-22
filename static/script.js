let map = L.map('map').setView([45.9045, 28.1925], 15);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

let markers = [];

function loadData() {
    fetch('/api/spots')
    .then(res => res.json())
    .then(data => {

        // reset
        markers.forEach(m => map.removeLayer(m));
        markers = [];

        let total = data.length;
        let free = 0;
        let occupied = 0;

        let zones = {};

        data.forEach(spot => {

            if (spot.status === "free") free++;
            else occupied++;

            // zone stats
            if (!zones[spot.zone]) {
                zones[spot.zone] = { total:0, free:0 };
            }

            zones[spot.zone].total++;
            if (spot.status === "free") zones[spot.zone].free++;

            // marker
            let color = spot.status === "free" ? "green" : "red";

            let marker = L.circleMarker([spot.lat, spot.lng], {
                color: color,
                radius: 8,
                fillOpacity: 0.8
            }).addTo(map);

            marker.bindPopup(`
                <b>${spot.zone}</b><br>
                Status: ${spot.status}
            `);

            markers.push(marker);
        });

        // UPDATE CARDS
        document.getElementById("totalSpots").innerText = total;
        document.getElementById("freeSpots").innerText = free;
        document.getElementById("occupiedSpots").innerText = occupied;

        document.getElementById("payPerUse").innerText = "0.20 EUR";
        document.getElementById("monthlyPlan").innerText = "4.99 EUR";
        document.getElementById("yearlyPlan").innerText = "39.99 EUR";

        // ZONES UI
        let zonesList = document.getElementById("zonesList");
        zonesList.innerHTML = "";

        for (let z in zones) {
            let div = document.createElement("div");
            div.className = "zone-card";

            div.innerHTML = `
                <h4>${z}</h4>
                <p>Libere: ${zones[z].free}</p>
                <p>Total: ${zones[z].total}</p>
            `;

            zonesList.appendChild(div);
        }
    });
}

// refresh automat
setInterval(loadData, 3000);
loadData();