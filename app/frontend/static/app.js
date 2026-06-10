function getToken() {
  return localStorage.getItem("access_token");
}

function authHeaders() {
  const token = getToken();
  return {
    "Authorization": `Bearer ${token}`,
  };
}

async function register() {
  const email = document.getElementById("register-email").value;
  const password = document.getElementById("register-password").value;

  const res = await fetch("/auth/register", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({email, password}),
  });

  const data = await res.json();
  document.getElementById("register-result").innerText = JSON.stringify(data, null, 2);
}

async function login() {
  const email = document.getElementById("login-email").value;
  const password = document.getElementById("login-password").value;

  const formData = new URLSearchParams();
  formData.append("username", email);
  formData.append("password", password);

  const res = await fetch("/auth/login", {
    method: "POST",
    headers: {"Content-Type": "application/x-www-form-urlencoded"},
    body: formData,
  });

  const data = await res.json();

  if (data.access_token) {
    localStorage.setItem("access_token", data.access_token);
  }

  document.getElementById("login-result").innerText = JSON.stringify(data, null, 2);
}

async function uploadCsv() {
  const fileInput = document.getElementById("csv-file");
  const file = fileInput.files[0];

  if (!file) {
    alert("請先選擇 CSV 檔案");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch("/imports/csv", {
    method: "POST",
    headers: authHeaders(),
    body: formData,
  });

  const data = await res.json();
  document.getElementById("upload-result").innerText = JSON.stringify(data, null, 2);
}

async function loadMonthlySpending() {
  const data = await getJson("/analytics/monthly-spending");
  document.getElementById("monthly-result").innerText = JSON.stringify(data, null, 2);
}

async function loadCategoryBreakdown() {
  const data = await getJson("/analytics/category-breakdown");
  document.getElementById("category-result").innerText = JSON.stringify(data, null, 2);
}

async function loadTopExpenses() {
  const data = await getJson("/analytics/top-expenses");
  document.getElementById("top-expenses-result").innerText = JSON.stringify(data, null, 2);
}

async function loadAnomalies() {
  const data = await getJson("/risk/anomalies");
  document.getElementById("anomalies-result").innerText = JSON.stringify(data, null, 2);
}

async function loadTransactions() {
  const data = await getJson("/transactions");
  document.getElementById("transactions-result").innerText = JSON.stringify(data, null, 2);
}

async function getJson(url) {
  const res = await fetch(url, {
    headers: authHeaders(),
  });
  return await res.json();
}
