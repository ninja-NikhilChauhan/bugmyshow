// Seat picking on the show page: click a free seat to pick it, click it again to drop it.
const picked = new Set();
document.querySelectorAll("button.seat[data-state=free]").forEach((button) => {
  button.addEventListener("click", () => {
    const seat = button.dataset.seat;
    if (picked.has(seat)) picked.delete(seat); else picked.add(seat);
    button.setAttribute("aria-pressed", picked.has(seat));
    button.setAttribute("aria-label", `${seat} ${picked.has(seat) ? "picked" : "free"}`);
    button.classList.toggle("picked", picked.has(seat));
    const list = [...picked];
    document.getElementById("seats").value = list.join(",");
    document.getElementById("picked").textContent =
      list.length ? `Selected: ${list.join(", ")} (${list.length})` : "No seats selected";
  });
});
