const carname = document.querySelectorAll('#carname');
const carnamedisplay = document.querySelectorAll('#carnamedis'); 
const options = document.querySelectorAll('.options');
const tables = document.querySelectorAll('.testridedata');


for(let i = 0; i < options.length; i++){
    options[i].addEventListener('click', function(){
        for(let j = 0; j < tables.length; j++){
            tables[j].classList.remove('active');
            options[j].classList.remove('active');
        }
        tables[i].classList.add('active');
        options[i].classList.add('active');
    })
}


for(let i = 0; i < carname.length; i++){
        carnamedisplay[i].innerHTML = carname[i].innerHTML;
        console.log(carname[i].innerHTML);

}