/* Permite reemplazar cualquiera de las seis imágenes por archivo o URL. */
document.addEventListener("DOMContentLoaded", () => {
  const slot = document.getElementById("image-slot");
  const fileInput = document.getElementById("image-file");
  const urlInput = document.getElementById("image-url");
  const applyButton = document.getElementById("apply-image");
  const status = document.getElementById("gallery-status");
  const images = [...document.querySelectorAll("#gallery-grid img")];
  let currentObjectUrl = null;

  function setImage(src) {
    const index = Number(slot.value);
    if (!images[index]) return;
    images[index].src = src;
    status.textContent = `Imagen ${index + 1} actualizada en la vista previa.`;
  }

  fileInput.addEventListener("change", () => {
    const file = fileInput.files && fileInput.files[0];
    if (!file) return;
    if (!file.type.startsWith("image/")) {
      status.textContent = "Seleccioná un archivo de imagen válido.";
      return;
    }
    if (currentObjectUrl) URL.revokeObjectURL(currentObjectUrl);
    currentObjectUrl = URL.createObjectURL(file);
    setImage(currentObjectUrl);
  });

  applyButton.addEventListener("click", () => {
    const url = urlInput.value.trim();
    if (!url) {
      status.textContent = "Pegá primero una URL de imagen.";
      return;
    }
    try {
      const parsed = new URL(url);
      if (!["http:", "https:"].includes(parsed.protocol)) throw new Error("Protocolo no válido");
      setImage(parsed.href);
    } catch {
      status.textContent = "La URL no parece válida. Usá una dirección que empiece con https://";
    }
  });
});
