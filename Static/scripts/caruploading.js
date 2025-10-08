const taskselect = document.getElementById("taskselect");
const testride = document.getElementById("testride");
const date = document.getElementById("date");
const brandselect = document.getElementById('brandname');
const cartype = document.getElementById('cartype');
const manufacturingYear = document.getElementById('manufacturingyear');
const registerationYear = document.getElementById('registerationyear');
const statelist = document.getElementById('state');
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


// Attaching time stamp to the car uploading page
document.querySelector('#file').addEventListener('click', function(){
    timestamp.value = currenttimestamp;
    console.log(currenttimestamp)
  })
  
  
const brands = ['Audi', 'Austin Martin', 'Bentley', 'Bmw', 'Bugatti', 'Cadillac', 'Datson', 'Ferrai', 'Ford', 'GMC', 'Honda', 'Hyundai', 'Isuzu', 'Jaguar', 'Jeep', 'Kia', 'Lamborgini', 'LandRover', 'Lexus', 'MG (Morris Garage)', 'Mahindra', 'Maruti Suzuki', 'Maserati', 'Mclaren', 'Mercedes', 'Mini', 'Mitsubushi', 'Nissan', 'Porsche', 'Renault', 'Rolls Royce', 'Skoda', 'Tata', 'Toyota', 'Volkswagon', 'Volvo']
const cartypes = ["SUV",
"HatchBack",
"Coupe",
"Sedan",
"Sports",
"Convertible",
"CrossOver",
"MiniVan",
"StationWagon"]

const States = ['Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh', 'Delhi', 'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jammu & Kashmir', 'Jharkhand', 'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal'];

const carEra = 1960;

  window.onload = function () {
    timestamp.value = currenttimestamp;
    console.log(currenttimestamp)
    for(i = 0; i < brands.length; i++){
        brandselect.innerHTML += `<option value="${brands[i]}">${brands[i]}</option>`
    }
    for(i = 0; i < cartypes.length; i++){
        cartype.innerHTML += `<option value="${cartypes[i]}">${cartypes[i]}</option>`
    }
    for(i = carEra;i < 2023;i++){
        manufacturingYear.innerHTML += `<option value="${i}">${i}</option>`
        registerationYear.innerHTML += `<option value="${i}">${i}</option>`
    }
    for(i = 0; i < States.length; i++){
        statelist.innerHTML += `<option value="${States[i]}">${States[i]}</option>`
    }
  };