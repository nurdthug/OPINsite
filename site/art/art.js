// Paint the wall: change one section's color and keep its text readable.
document.querySelectorAll('.paint input').forEach(i => i.addEventListener('change', () => {
  const wall = i.closest('.wall'), n = parseInt(i.value.slice(1), 16);
  const dark = .299 * (n >> 16) + .587 * (n >> 8 & 255) + .114 * (n & 255) < 150;
  wall.style.setProperty('--wall', i.value);
  wall.classList.toggle('on-dark', dark); wall.classList.toggle('on-light', !dark);
}));
