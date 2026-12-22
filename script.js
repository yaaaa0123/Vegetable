
const imageInput = document.getElementById("imageInput");
const uploadBtn = document.getElementById("uploadBtn");
const previewArea = document.getElementById("previewArea");

let selectedFile = null;
let currentImageURL = null;

// 選擇圖片
uploadBtn.addEventListener("click", () => {
    imageInput.click();
});

// 圖片選取
imageInput.addEventListener("change", () => {
    const file = imageInput.files[0];

    if (!file) return;

    if (!["image/jpeg", "image/png"].includes(file.type)) {
        alert("請選擇 JPG 或 PNG 圖片！");
        imageInput.value = "";
        return;
    }

    selectedFile = file;

    // 釋放舊圖片網址
    if (currentImageURL) {
        URL.revokeObjectURL(currentImageURL);
    }

    currentImageURL = URL.createObjectURL(file);

    // 顯示圖片預覽與辨識按鈕
    previewArea.innerHTML = `
        <p>圖片預覽</p>

        <img
            src="${currentImageURL}"
            alt="蔬菜照片預覽"
        >

        <br><br>

        <button id="analyzeBtn">
            開始辨識
        </button>

        <p id="status"></p>
        <div id="result"></div>
    `;

    document
        .getElementById("analyzeBtn")
        .addEventListener("click", uploadToBackend);
});

// 傳送圖片至 FastAPI
async function uploadToBackend() {

    if (!selectedFile) return;

    const analyzeBtn = document.getElementById("analyzeBtn");
    const status = document.getElementById("status");
    const result = document.getElementById("result");

    const formData = new FormData();
    formData.append("file", selectedFile);

    analyzeBtn.disabled = true;
    status.textContent = "正在上傳圖片，請稍候...";
    result.innerHTML = "";

    try {
        const apiURL =
            `http://${window.location.hostname}:8000/upload`;

        const response = await fetch(apiURL, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "圖片上傳失敗");
        }

        status.textContent = "圖片成功傳送至後端！";

        result.innerHTML = `
            <p>檔案名稱：${escapeHTML(data.filename)}</p>
            <p>圖片格式：${escapeHTML(data.content_type)}</p>
            <p>目前尚未執行 AI 模型辨識。</p>
        `;

    } catch (error) {
        status.textContent = "上傳失敗：" + error.message;

    } finally {
        analyzeBtn.disabled = false;
    }
}

// 避免檔案名稱直接插入 HTML
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}
