
function reloadPage() {
  location.reload();
}

function loadPage(page) {
    fetch(`pages/${page}.html`)
        .then(res => res.text())
        .then(data => {
        document.getElementById("content").innerHTML = data;
        // Sau khi load, gọi render nếu cần
        if (page === 'room' && typeof renderRooms === 'function') renderRooms();
        if (page === 'status' && typeof renderStatus === 'function') renderStatus();
        });
    }

function LoadPage(page) {
    fetch(`${page}.html`)
        .then(res => res.text())
        .then(data => {
        document.getElementById("content").innerHTML = data;
        });
} 
