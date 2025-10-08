let currentdate = new Date();
let cday = currentdate.getDate();
let cmonth = currentdate.getMonth() + 1;
let cyear = currentdate.getFullYear();
let workallotmentdates = document.getElementById("workallotmentdate");
let taskselection = document.getElementById("taskselect");
let testRideSelectInput = document.getElementById("testride");
let testRideSelectionCar = document.getElementById("testrideselect");
let TestRideCarsAlreadyAlloted = document.querySelectorAll(".Workalloted");

let dateString = `${String(cyear)}-${
  cmonth < 10 ? "0" + cmonth : String(cmonth)
}-${cday < 10 ? "0" + cday : String(cday)}`;

window.onload = function () {
  workallotmentdates.min = dateString;
  console.log(dateString, cday, cmonth, cyear);
};

// testride data
// Car's Available for Testride
const PendingTestridestoDo = document.querySelectorAll(
  ".PendingTestrideDetails",
);
const [...PendingTestrideId] = document.querySelectorAll(".PendingTestrideId");
const TimingsOfTestrides = [];
const Carids = [];
const TestrideId = [];
const [...x] = TestRideCarsAlreadyAlloted;
const ids = x.filter((id) => id.innerHTML != 0);
for (let i = 0; i < PendingTestridestoDo.length; i++) {
  let Available = false;
  for (let j of ids) {
    if (j.innerHTML == PendingTestrideId[i].innerHTML) {
      Available = true;
      break;
    }
  }
  if (Available === false) {
    TimingsOfTestrides.push(PendingTestridestoDo[i].id);
    Carids.push(PendingTestridestoDo[i].innerHTML);
    TestrideId.push(PendingTestrideId[i].innerHTML);
    let option = document.createElement("option");
    option.value = PendingTestrideId[i].innerHTML;
    option.innerHTML = PendingTestridestoDo[i].innerHTML;
    testRideSelectionCar.append(option);
  } else {
    continue;
  }
}

console.log(TimingsOfTestrides, Carids, TestrideId);

taskselection.addEventListener("change", () => {
  if (taskselection.value === "Test Ride") {
    testRideSelectInput.classList.remove("hidden");
  } else {
    testRideSelectInput.classList.add("hidden");
  }
});

testRideSelectionCar.addEventListener("change", () => {
  for (let i = 0; i < TestrideId.length; i++) {
    if (testRideSelectionCar.value === TestrideId[i]) {
      workallotmentdates.value = TimingsOfTestrides[i];
      testrideDateAvailable = true;
    }
  }
  if (testRideSelectionCar.value === "default") {
    workallotmentdates.value = dateString;
  }
});
