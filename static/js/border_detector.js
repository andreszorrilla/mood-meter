const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const overlay = document.getElementById("overlay");
const processedCanvas = document.getElementById("processedCanvas");

const ctx = canvas.getContext("2d");
const overlayCtx = overlay.getContext("2d");

async function startCamera() {
  const stream = await navigator.mediaDevices.getUserMedia({
    video: { facingMode: "environment" },
    audio: false
  });

  video.srcObject = stream;

  return new Promise((resolve) => {
    video.onloadedmetadata = () => {
      video.play();
      resolve();
    };
  });
}

function drawPolygon(points) {
  overlayCtx.clearRect(0, 0, overlay.width, overlay.height);

  if (!points || points.length !== 4) return;

  overlayCtx.strokeStyle = "lime";
  overlayCtx.lineWidth = 4;
  overlayCtx.beginPath();
  overlayCtx.moveTo(points[0].x, points[0].y);

  for (let i = 1; i < 4; i++) {
    overlayCtx.lineTo(points[i].x, points[i].y);
  }

  overlayCtx.closePath();
  overlayCtx.stroke();
}

function detectPaper() {
  if (video.readyState !== 4) {
    requestAnimationFrame(detectPaper);
    return;
  }

  ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

  let src = cv.imread(canvas);
  let gray = new cv.Mat();
  let blur = new cv.Mat();
  let edges = new cv.Mat();
  let contours = new cv.MatVector();
  let hierarchy = new cv.Mat();

  cv.cvtColor(src, gray, cv.COLOR_RGBA2GRAY);
  cv.GaussianBlur(gray, blur, new cv.Size(5, 5), 0);
  cv.Canny(blur, edges, 50, 150);

  let kernel = cv.Mat.ones(3, 3, cv.CV_8U);
  cv.dilate(edges, edges, kernel);

  // mostrar canny SIEMPRE
  cv.imshow(processedCanvas, edges);



  src.delete();
  gray.delete();
  blur.delete();
  edges.delete();
  hierarchy.delete();
  kernel.delete();

  requestAnimationFrame(detectPaper);
}

async function init() {
  console.log("OpenCV listo");
  await startCamera();
  detectPaper();
}

if (window.cvReady) {
  init();
} else {
  window.addEventListener("opencv-ready", init);
}