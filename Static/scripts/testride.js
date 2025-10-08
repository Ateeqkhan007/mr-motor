let hiddendate = document.getElementById('currentDate');
const currentdate = new Date();
let day = currentdate.getDate();
let month = currentdate.getMonth() + 1;
let year = currentdate.getFullYear();
let todaydateforDB = `${year}-${month >= 10 ? month : '0' + month}-${day >= 10 ? day : '0' + day}`;
let testrideday = document.getElementById('DateofTestRide');
let sumoftodayDate = `${year}${month >= 10 ? month : '0' + month}${day >= 10 ? day : '0' + day}`;
let userdate = '';
let sumofuserdate = '';
let errordisplay = document.getElementById('Errormessage');
window.onload = function(){
    hiddendate.value = todaydateforDB;
    // Set minimum date to today to prevent past date selection
    testrideday.min = todaydateforDB;
}

testrideday.addEventListener('change', function(){
    const selectedDate = new Date(testrideday.value);
    const today = new Date();
    today.setHours(0, 0, 0, 0); // Reset time to start of day for accurate comparison
    
    if(selectedDate < today){
        errordisplay.innerHTML = `Past Date Selected - Please choose today or a future date`;
        errordisplay.classList.add('active');
        testrideday.value = ''; // Clear invalid selection
    }else if(selectedDate.getTime() === today.getTime()){
        errordisplay.innerHTML = `Same day booking not available - Please choose a future date`;
        errordisplay.classList.add('active');
        testrideday.value = ''; // Clear invalid selection
    }else{
        errordisplay.classList.remove('active');
        errordisplay.innerHTML = '';
    }
})