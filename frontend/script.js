const API = "http://127.0.0.1:8000";

function showOutput(data) {
    document.getElementById("output").textContent =
        JSON.stringify(data, null, 2);
}

async function addWarehouse() {
    const res = await fetch(`${API}/warehouses`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            name: document.getElementById("w-name").value,
            location: document.getElementById("w-location").value
        })
    });
    showOutput(await res.json());
}

async function addProduct() {
    const res = await fetch(`${API}/products`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            name: document.getElementById("p-name").value,
            sku: document.getElementById("p-sku").value,
            quantity: parseInt(document.getElementById("p-qty").value),
            warehouse_id: parseInt(document.getElementById("p-warehouse").value),
            low_stock_threshold: 5
        })
    });
    showOutput(await res.json());
}

async function inboundStock() {
    const id = document.getElementById("in-id").value;
    const qty = document.getElementById("in-qty").value;

    const res = await fetch(`${API}/stock/inbound/${id}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quantity: parseInt(qty) })
    });
    showOutput(await res.json());
}

async function outboundStock() {
    const id = document.getElementById("out-id").value;
    const qty = document.getElementById("out-qty").value;

    const res = await fetch(`${API}/stock/outbound/${id}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quantity: parseInt(qty) })
    });
    showOutput(await res.json());
}
async function loadProducts() {
    const res = await fetch(`${API}/products`);
    const data = await res.json();

    const tbody = document.querySelector("#productTable tbody");
    tbody.innerHTML = "";

    data.forEach(p => {
        tbody.innerHTML += `
            <tr>
                <td>${p.id}</td>
                <td>${p.name}</td>
                <td>${p.sku}</td>
                <td>${p.quantity}</td>
                <td>${p.warehouse_id}</td>
            </tr>
        `;
    });
}

async function loadTransactions() {
    let url = `${API}/transactions`;

    const pid = document.getElementById("txn-product-id").value;
    if (pid) url += `?product_id=${pid}`;

    const res = await fetch(url);
    const data = await res.json();

    const tbody = document.querySelector("#txnTable tbody");
    tbody.innerHTML = "";

    data.forEach(t => {
        tbody.innerHTML += `
            <tr>
                <td>${t.id}</td>
                <td>${t.product_id}</td>
                <td>${t.type}</td>
                <td>${t.quantity}</td>
                <td>${t.timestamp}</td>
            </tr>
        `;
    });
}
