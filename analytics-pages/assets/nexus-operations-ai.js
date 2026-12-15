(() => {
  const show = (id, text) => {
    const node = document.getElementById(id);
    if (node) node.textContent = text;
  };
  show("nexus-ai-model", "Private");
  show("nexus-ai-output", "Fleet briefings are available only in the authenticated Nexus dashboard.");
  show("nexus-ai-meta", "This public page shows a static snapshot.");
  const button = document.getElementById("nexus-ai-generate");
  if (button) button.hidden = true;
})();
