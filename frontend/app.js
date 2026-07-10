const API_URL = "http://127.0.0.1:8000";

async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  const errorEl = document.getElementById("error");
  errorEl.textContent = "";

  try {
    const res = await fetch(`${API_URL}/api/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify({ username, password })
    });

    if (!res.ok) {
      const data = await res.json();
      errorEl.textContent = data.detail || "Error al iniciar sesión";
      return;
    }

    const data = await res.json();
    localStorage.setItem("scopes", JSON.stringify(data.scopes));
    window.location.href = "dashboard.html";
  } catch (err) {
    errorEl.textContent = "No se pudo conectar con el servidor";
  }
}

async function cargarAcuerdos() {
  const scopes = JSON.parse(localStorage.getItem("scopes") || "[]");
  const puedeEscribir = scopes.includes("write:acuerdos");

  if (puedeEscribir) {
    document.getElementById("form-container").style.display = "block";
  }

  const res = await fetch(`${API_URL}/api/acuerdos`, {
    credentials: "include"
  });

  if (!res.ok) {
    window.location.href = "login.html";
    return;
  }

  const acuerdos = await res.json();
  const lista = document.getElementById("lista-acuerdos");
  lista.innerHTML = "";

  acuerdos.forEach(a => {
    const div = document.createElement("div");
    div.className = "acuerdo";
    div.innerHTML = `
      <h3>${a.titulo}</h3>
      <p>${a.descripcion || ""}</p>
      <p class="estado">Estado: ${a.estado}</p>
      ${puedeEscribir ? `
        <select onchange="cambiarEstado('${a.id}', this.value)">
          <option value="Pendiente" ${a.estado === "Pendiente" ? "selected" : ""}>Pendiente</option>
          <option value="En Negociación" ${a.estado === "En Negociación" ? "selected" : ""}>En Negociación</option>
          <option value="Cerrado" ${a.estado === "Cerrado" ? "selected" : ""}>Cerrado</option>
        </select>
      ` : ""}
    `;
    lista.appendChild(div);
  });
}

async function crearAcuerdo() {
  const titulo = document.getElementById("titulo").value;
  const descripcion = document.getElementById("descripcion").value;

  await fetch(`${API_URL}/api/acuerdos`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify({ titulo, descripcion })
  });

  document.getElementById("titulo").value = "";
  document.getElementById("descripcion").value = "";
  cargarAcuerdos();
}

async function cambiarEstado(id, estado) {
  await fetch(`${API_URL}/api/acuerdos/${id}/estado`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify({ estado })
  });
  cargarAcuerdos();
}