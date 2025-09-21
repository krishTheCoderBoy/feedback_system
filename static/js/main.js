/* main.js: mobile menu, toasts, star rating interaction, sidebar toggle */

function showToast(type="success", message="") {
  const container = document.getElementById("toastContainer");
  if (!container) return;
  const item = document.createElement("div");
  item.className = `toast ${type}`;
  item.innerHTML = `<div class="title">${type === "success" ? "Success" : "Error"}</div><div class="msg">${message}</div>`;
  container.appendChild(item);
  setTimeout(()=> {
    item.style.opacity = 0;
    item.style.transform = "translateX(8px)";
    setTimeout(()=> item.remove(), 400);
  }, 3500);
}

/* Mobile menu toggle */
const mobileBtn = document.getElementById("mobileMenuBtn");
if (mobileBtn) {
  mobileBtn.addEventListener("click", () => {
    const topnav = document.querySelector(".topnav");
    if (topnav.style.display === "block") topnav.style.display = "";
    else topnav.style.display = "block";
  });
}

/* Star rating setup:
   Each .stars element should have data-input attribute with the name of the hidden input.
   Clicking a star sets the hidden input value (1..5) and toggles classes.
*/
function initStars() {
  const starsWrappers = document.querySelectorAll(".stars");
  starsWrappers.forEach(wrapper => {
    // create 5 stars
    wrapper.innerHTML = "";
    for (let i=1;i<=5;i++) {
      const s = document.createElement("span");
      s.className = "star";
      s.innerHTML = "★";
      s.dataset.value = i;
      wrapper.appendChild(s);
    }
    // initial highlight (default 5)
    updateStars(wrapper, 5);

    wrapper.addEventListener("click", (e) => {
      if (!e.target.classList.contains("star")) return;
      const val = parseInt(e.target.dataset.value);
      updateStars(wrapper, val);
      // set hidden input
      const inputName = wrapper.dataset.input;
      if (inputName) {
        const hidden = document.querySelector(`input[name="${inputName}"]`);
        if (hidden) hidden.value = val;
      }
    });

    wrapper.addEventListener("mouseover", (e)=>{
      if (!e.target.classList.contains("star")) return;
      const val = parseInt(e.target.dataset.value);
      updateStars(wrapper, val, true);
    });
    wrapper.addEventListener("mouseout", (e)=>{
      const inputName = wrapper.dataset.input;
      let current = 5;
      if (inputName) {
        const hidden = document.querySelector(`input[name="${inputName}"]`);
        if (hidden) current = parseInt(hidden.value) || 5;
      }
      updateStars(wrapper, current);
    });
  });

  function updateStars(wrapper, count, hover=false){
    const stars = wrapper.querySelectorAll(".star");
    stars.forEach(s=>{
      const v = parseInt(s.dataset.value);
      if (v <= count) s.classList.add("active"); else s.classList.remove("active");
      s.style.opacity = hover && v>count ? 0.6 : 1;
    });
  }
}

/* Auto initialize on DOM ready */
document.addEventListener("DOMContentLoaded", () => {
  initStars();
});

/* Optional helper: show toast by calling showToast('success','Message') */
window.showToast = showToast;


// Dark mode toggle
const themeToggle = document.getElementById("themeToggle");
if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    const isDark = document.body.classList.contains("dark");
    themeToggle.textContent = isDark ? "☀️" : "🌙";
    localStorage.setItem("theme", isDark ? "dark" : "light");
  });

  // load saved theme
  if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
    themeToggle.textContent = "☀️";
  }
}

