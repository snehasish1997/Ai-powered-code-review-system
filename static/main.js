async function postJSON(url, data) {
  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return resp.json();
}

document.getElementById("fileinput").addEventListener("change", async (ev) => {
  const f = ev.target.files[0];
  if (!f) return;
  const txt = await f.text();
  document.getElementById("code").value = txt;
  document.getElementById("filename").value = f.name;
});

document.getElementById("run").addEventListener("click", async () => {
  const code = document.getElementById("code").value;
  const filename = document.getElementById("filename").value || "uploaded.py";
  const use_ai = document.getElementById("use_ai").checked;

  const status = document.getElementById("status");
  status.textContent = "Running analysis…";

  try {
    const result = await postJSON("/review", { code, filename, use_ai });
    document.getElementById("report").textContent = JSON.stringify(result, null, 2);
    status.textContent = "Done";
  } catch (err) {
    status.textContent = "Error: " + err.message;
  }
});
