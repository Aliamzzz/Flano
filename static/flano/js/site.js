document.addEventListener("click", async (event) => {
  const button = event.target.closest(".share-post");
  if (!button) return;

  const url = button.dataset.shareUrl;
  const originalText = button.textContent.trim();
  try {
    if (navigator.share) {
      await navigator.share({ title: document.title, url });
      return;
    }
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(url);
      button.textContent = "پیوند کپی شد";
      window.setTimeout(() => { button.textContent = originalText; }, 1800);
      return;
    }
    window.prompt("پیوند پست را کپی کن:", url);
  } catch (error) {
    if (error.name !== "AbortError") window.prompt("پیوند پست را کپی کن:", url);
  }
});
