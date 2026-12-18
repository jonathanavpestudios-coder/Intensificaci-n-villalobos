/* Carga un video desde una URL compatible o desde un archivo local. */
document.addEventListener("DOMContentLoaded", () => {
  const frame = document.getElementById("video-frame");
  const urlInput = document.getElementById("video-url");
  const applyButton = document.getElementById("apply-video-url");
  const fileInput = document.getElementById("video-file");
  const status = document.getElementById("video-status");
  let localVideoUrl = null;

  function youtubeEmbed(value) {
    try {
      const url = new URL(value);
      let id = "";
      if (url.hostname.includes("youtu.be")) id = url.pathname.slice(1);
      else if (url.hostname.includes("youtube.com")) {
        if (url.pathname === "/watch") id = url.searchParams.get("v") || "";
        else if (url.pathname.startsWith("/embed/")) id = url.pathname.split("/")[2] || "";
        else if (url.pathname.startsWith("/shorts/")) id = url.pathname.split("/")[2] || "";
      }
      return /^[a-zA-Z0-9_-]{11}$/.test(id) ? `https://www.youtube-nocookie.com/embed/${id}` : null;
    } catch { return null; }
  }

  applyButton.addEventListener("click", () => {
    const value = urlInput.value.trim();
    if (!value) { status.textContent = "Pegá una URL de YouTube o un enlace directo al video."; return; }
    const embed = youtubeEmbed(value);
    if (embed) {
      frame.innerHTML = `<iframe src="${embed}" title="Video explicativo del proyecto" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
      status.textContent = "Video de YouTube cargado.";
      return;
    }
    try {
      const url = new URL(value);
      if (!["http:", "https:"].includes(url.protocol) || !/\.(mp4|webm|ogg)(\?.*)?$/i.test(url.href)) throw new Error();
      frame.innerHTML = "";
      const video = document.createElement("video");
      video.controls = true;
      video.playsInline = true;
      video.src = url.href;
      frame.appendChild(video);
      status.textContent = "Video directo cargado.";
    } catch {
      status.textContent = "No se reconoció el enlace. Probá con una URL de YouTube o un enlace directo a MP4, WebM u OGG.";
    }
  });

  fileInput.addEventListener("change", () => {
    const file = fileInput.files && fileInput.files[0];
    if (!file) return;
    if (!file.type.startsWith("video/")) { status.textContent = "Seleccioná un archivo de video válido."; return; }
    if (localVideoUrl) URL.revokeObjectURL(localVideoUrl);
    localVideoUrl = URL.createObjectURL(file);
    frame.innerHTML = "";
    const video = document.createElement("video");
    video.controls = true;
    video.playsInline = true;
    video.src = localVideoUrl;
    frame.appendChild(video);
    status.textContent = "Video local cargado para esta vista previa. Para publicarlo, guardalo en la carpeta videos y usá su ruta.";
  });
});
