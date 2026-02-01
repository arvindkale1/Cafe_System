// Sidebar active link
document.querySelectorAll(".sidebar a").forEach(link => {
  if (link.href === window.location.href) {
    link.classList.add("active");
  }
});

// Toast message
function toast(msg) {
  const t = document.createElement("div");
  t.innerText = msg;
  t.style.position = "fixed";
  t.style.bottom = "30px";
  t.style.right = "30px";
  t.style.background = "#ff8a3d";
  t.style.color = "white";
  t.style.padding = "12px 18px";
  t.style.borderRadius = "12px";
  t.style.boxShadow = "0 10px 25px rgba(0,0,0,0.2)";
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 3000);
}
