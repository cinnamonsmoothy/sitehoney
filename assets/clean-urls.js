(() => {
  const path = location.pathname;
  if (/\/index\.html$/i.test(path)) {
    history.replaceState(history.state, '', path.replace(/index\.html$/i, '') + location.search + location.hash);
  }
})();
