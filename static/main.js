const el = document.getElementById("countdown");
const days = Math.ceil((new Date(el.dataset.start) - Date.now()) / 86400000);
if (days > 0) {
  el.textContent = days === 1 ? "Less than a day to go" : `${days} days to go`;
  el.hidden = false;
}
