let links = document.querySelectorAll(".navigation-link");
let title = document.querySelector(".title").id;
const taskselect = document.getElementById("taskselect");
const testride = document.getElementById("testride");
const testrideselect = document.getElementById('testrideselect');
const workallotmentdate = document.getElementById('workallotmentdate');
const date = document.getElementById("date");
let presentdate = new Date();
let day = presentdate.getDate();
let month = presentdate.getMonth() + 1;
let year = presentdate.getFullYear();
let hours = presentdate.getHours();
let minutes = presentdate.getMinutes();
let seconds = presentdate.getSeconds();
console.log(day, month, year);
const currentdatesum = day + month + year;
const currenttimestamp = String(day) + String(month) + String(year) + 'T' + String(hours) + String(minutes) + String(seconds);
console.log(currentdatesum);
let timeerror = document.getElementById("timeerror");
let timecross = document.getElementById("crossfortime");
let timestamp = document.getElementById("timestamp");

for (let i = 0; i < links.length; i++) {
  links[i].addEventListener("click", function () {
    if (links[i] == title){
      for (let j = 0; j < links.length; j++) {
        links[j].classList.remove("active");
      }
      links[i].classList.add("active");
      console.log(title);
    }
  });
}


for (let i = 0; i < links.length; i++) {
  if (links[i].id == title) {
    links[i].classList.add("active");
  }
}


// Attaching time stamp to the car uploading page
// document.querySelector('#file').addEventListener('click', function(){
//   timestamp.value = currenttimestamp;
//   console.log(currenttimestamp)
// })

taskselect.addEventListener('change', function(){
  if (taskselect.value == "Test Ride"){
    testride.classList.remove('hidden');
  }else{
    testride.classList.add('hidden');
  }
});


window.onload = function () {
  timestamp.value = currenttimestamp;
  console.log(currenttimestamp)
};