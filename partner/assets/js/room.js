let rooms = JSON.parse(localStorage.getItem("rooms")) || [];

function addRoom() {
  let currentHotel = JSON.parse(localStorage.getItem("currentHotel"));

  if (!currentHotel) {
    alert("⚠️ Hãy chọn khách sạn trước!");
    return;
  }

  let type = document.getElementById("type").value;
  let price = document.getElementById("price").value;
  let qty = document.getElementById("qty").value;

  let room = {
    id: Date.now(),
    hotelName: currentHotel.name,
    type,
    price,
    qty,
    status: "Trống"
  };

  rooms.push(room);
  localStorage.setItem("rooms", JSON.stringify(rooms));

  renderRooms();
}


function renderRooms() {
  let currentHotel = JSON.parse(localStorage.getItem("currentHotel"));
  let html = "";

  if (!currentHotel) {
    document.getElementById("roomList").innerHTML = "<tr><td colspan='5'>Chưa chọn khách sạn</td></tr>";
    document.getElementById("hotelName").innerText = "";
    return;
  }

  document.getElementById("hotelName").innerText = "Khách sạn: " + currentHotel.name;

  let filtered = rooms.filter(r => r.hotelName === currentHotel.name);

  if (filtered.length === 0) {
    html = "<tr><td colspan='5'>Không có phòng nào trong khách sạn này</td></tr>";
  } else {
    filtered.forEach(r => {
      html += `
        <tr>
          <td>${r.type}</td>
          <td>${r.price}</td>
          <td>${r.qty}</td>
          <td>${r.status}</td>
          <td><button onclick="deleteRoom(${r.id})">Xóa</button></td>
        </tr>
      `;
    });
  }

  document.getElementById("roomList").innerHTML = html;
}

function deleteRoom(id) {
  rooms = rooms.filter(r => r.id !== id);
  localStorage.setItem("rooms", JSON.stringify(rooms));
  renderRooms();
}


function renderStatus() {
  let currentHotel = JSON.parse(localStorage.getItem("currentHotel"));
  let html = "";

  if (!currentHotel) {
    document.getElementById("statusList").innerHTML = "<p>Chưa chọn khách sạn</p>";
    return;
  }

  let filtered = rooms.filter(r => r.hotelName === currentHotel.name);

  if (filtered.length === 0) {
    document.getElementById("statusList").innerHTML = "<p>Không có phòng nào trong khách sạn này</p>";
    return;
  }

  filtered.forEach(r => {
    html += `
      <div>
        <span>${r.type} - ${r.price} - ${r.qty}</span>
        <select onchange="updateStatus(${r.id}, this.value)">
          <option value="Trống" ${r.status === "Trống" ? "selected" : ""}>Trống</option>
          <option value="Đã đặt" ${r.status === "Đã đặt" ? "selected" : ""}>Đã đặt</option>
          <option value="Bảo trì" ${r.status === "Bảo trì" ? "selected" : ""}>Bảo trì</option>
        </select>
      </div>
    `;
  });

  document.getElementById("statusList").innerHTML = html;
}

function updateStatus(id, status) {
  let room = rooms.find(r => r.id === id);
  if (room) {
    room.status = status;
    localStorage.setItem("rooms", JSON.stringify(rooms));
  }
}

renderStatus();