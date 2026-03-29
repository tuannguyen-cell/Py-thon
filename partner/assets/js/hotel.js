let hotels = JSON.parse(localStorage.getItem("hotels")) || [];

function showTab(tab) {
  document.getElementById("addHotel").style.display = tab === "add" ? "block" : "none";
  document.getElementById("selectHotel").style.display = tab === "select" ? "block" : "none";

  if (tab === "select") renderHotelList();
}

function addHotel() {
  let name = document.getElementById("name").value;
  let address = document.getElementById("address").value;
  let desc = document.getElementById("desc").value;

  hotels.push({ name, address, desc });
  localStorage.setItem("hotels", JSON.stringify(hotels));

  alert("Đã thêm khách sạn!");
}

function renderHotelList() {
  let select = document.getElementById("hotelList");
  select.innerHTML = "";

  hotels.forEach((h, i) => {
    let option = `<option value="${i}">${h.name}</option>`;
    select.innerHTML += option;
  });
}

function chooseHotel() {
  let index = document.getElementById("hotelList").value;
  let selected = hotels[index];

  // lưu khách sạn đang chọn
  localStorage.setItem("currentHotel", JSON.stringify(selected));

  alert("Đã chọn khách sạn: " + selected.name);
}