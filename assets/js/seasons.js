/* The crystal ball turns the year: first click shows the current season, each click
   after that moves on one, and after all four the page goes back to plain. */
(() => {
  const ball = document.getElementById('crystal');
  if (!ball) return;

  const root = document.documentElement;
  const seasons = ['winter', 'spring', 'summer', 'fall'];
  // Dec-Feb winter, Mar-May spring, Jun-Aug summer, Sep-Nov fall
  const today = Math.floor(((new Date().getMonth() + 1) % 12) / 3);
  let clicks = 0;

  ball.addEventListener('click', () => {
    clicks = (clicks + 1) % 5;
    if (clicks) root.dataset.season = seasons[(today + clicks - 1) % 4];
    else delete root.dataset.season;
    ball.setAttribute('aria-label', `Season: ${root.dataset.season || 'off'}. Click for the next one`);
  });
})();
